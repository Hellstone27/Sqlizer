from typing import TypedDict, List

from langchain_community.tools import QuerySQLDatabaseTool
from langgraph.constants import START, END
from langgraph.graph import StateGraph
from pydantic import BaseModel

from Business.Models.searchResponseDto import SearchResponseDto
from Core.constants import SQL_PROPERTY_DETAILS_VIEW
from Core.prompts import GENERATE_SEARCH_RESPONSE_PROMPT
from Core.setup import initAgenticPromptTemplate


class SearchState(TypedDict):
    question: str
    query: str
    result: str
    answer: str


class SearchResponseModel(BaseModel):
    result: List[SearchResponseDto]


class SearchService:
    def __init__(self, aiDB, agent, model):
        self.aiDB = aiDB
        self.agent = agent
        self.model = model

    async def generateQueryAsync(self, state: SearchState):
        """Generate SQL query to fetch information."""
        agentInput = {
            "dialect": self.aiDB.dialect,
            "top_k": 50,
            "view_info": SQL_PROPERTY_DETAILS_VIEW,
            "input": state["question"],
        }

        promptTemplate = initAgenticPromptTemplate()
        prompt = promptTemplate.invoke(agentInput)

        response = await self.agent.ainvoke(prompt)
        return {"query": response["structured_response"].query or response}

    async def executeQueryAsync(self, state: SearchState):
        """Execute SQL query to fetch information."""
        execute_query_tool = QuerySQLDatabaseTool(db=self.aiDB)
        return {"result": await execute_query_tool.ainvoke({"query": state["query"]})}

    async def generateResponseAsync(self, state: SearchState):
        """Format the result"""
        print(state["result"])
        prompt = GENERATE_SEARCH_RESPONSE_PROMPT.format(
            question=state["question"],
            query=state["query"],
            result=state["result"]
        )
        structuredModel = self.model.with_structured_output(SearchResponseModel)
        response = await structuredModel.ainvoke(prompt)
        return {"answer": response.result}

    def buildAgenticWorkflow(self):
        workflow = StateGraph(state_schema=SearchState)
        workflow.add_sequence([self.generateQueryAsync, self.executeQueryAsync, self.generateResponseAsync])
        workflow.add_edge(START, "generateQueryAsync")
        workflow.add_edge("generateResponseAsync", END)
        return workflow.compile()

    async def executeAgenticWorkflowAsync(self, question):
        agenticWorkflow = self.buildAgenticWorkflow()
        finalState = await agenticWorkflow.ainvoke({"question": question})
        if finalState and "answer" in finalState:
            return finalState["answer"]
        else:
            print(f"{question} : No answer generated.")
            return ""
