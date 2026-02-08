from typing import TypedDict, Annotated

from langchain_core.tools import tool
from langgraph.checkpoint.memory import MemorySaver
from langgraph.constants import START
from langgraph.graph import StateGraph, add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.types import interrupt

from Business.Models.propertyResponseDto import PropertyResponseDto
from Core.prompts import CHAT_SYSTEM_PROMPT


class ChatState(TypedDict):
    messages: Annotated[list, add_messages]
    propertyDetail: PropertyResponseDto


class ChatService:
    def __init__(self, model):
        self.model = model
        self.threadId = None

    @tool
    def humanAssistance(self, state: ChatState) -> str:
        """Request assistance from a human."""
        human_response = interrupt({"query": state["messages"][-1]["content"]})
        return human_response["data"]

    async def generateResponseAsync(self, state: ChatState):
        """Generate response"""
        modelWithTools = self.model.bind_tools([self.humanAssistance])
        prompt = CHAT_SYSTEM_PROMPT.format(userQuery=state["messages"], propertyDetail=state["propertyDetail"])
        response = await modelWithTools.ainvoke(prompt)
        return {"messages": response}

    def buildChatWorkflow(self):
        workflow = StateGraph(state_schema=ChatState)
        toolNode = ToolNode(tools=[self.humanAssistance])
        workflow.add_node("generateResponse", self.generateResponseAsync)
        workflow.add_node("tools", toolNode)
        workflow.add_edge(START, "generateResponse")
        workflow.add_conditional_edges("generateResponse", tools_condition)
        workflow.add_edge("tools", "generateResponse")
        memory = MemorySaver()  # in-memory todo sql or postgres
        return workflow.compile(memory)

    async def executeChatWorkflowAsync(self, message, threadId, propertyDetail):
        chatWorkflow = self.buildChatWorkflow()
        state = {
            "messages": [{"role": "user", "content": message}],
            "propertyDetail": propertyDetail,
            "threadId": threadId
        }
        config = {"configurable": {"thread_id": threadId}}
        async for event in chatWorkflow.astream(state, config):
            yield event
