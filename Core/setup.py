from langchain.agents.agent_toolkits import create_retriever_tool
from langchain_community.utilities import SQLDatabase
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_openai import AzureChatOpenAI, AzureOpenAIEmbeddings
from langgraph.prebuilt import create_react_agent
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import declarative_base

from Core.constants import SQL_SELECT_COUNTRIES, SQL_SELECT_STATES, SQL_SELECT_CITIES, SQL_SELECT_TOWNS, \
    SQL_SELECT_CURRENCIES, SQL_SELECT_DEAL_TYPES, SQL_SELECT_PROPERTY_TYPES, SQL_SELECT_ORIENTATIONS, \
    SQL_SELECT_FEATURES
from Core.prompts import RETRIEVER_TOOL_DESCRIPTION, SEARCH_SYSTEM_PROMPT_TEMPLATE, \
    SEARCH_USER_PROMPT_TEMPLATE


class QueryOutput(BaseModel):
    query: str


Base = declarative_base()


def initDBServer(connStr):
    engine = create_async_engine(connStr)
    dataBaseSessionMaker = async_sessionmaker(autocommit=False, autoflush=False, bind=engine)

    return dataBaseSessionMaker


def initAgenticDb(config):
    return SQLDatabase.from_uri(config["agenticDbConnStr"])


def initModel(config):
    return AzureChatOpenAI(
        openai_api_key=config["azureLLMModelKey"],
        azure_endpoint=config["azureOpenAIEndpoint"],
        azure_deployment=config["azureLLMModelDeploymentName"],
        openai_api_version=config["azureLLMModelVersion"],
    )


def initEmbeddings(config):
    return AzureOpenAIEmbeddings(
        openai_api_key=config["azureEmbeddingModelKey"],
        azure_endpoint=config["azureOpenAIEndpoint"],
        azure_deployment=config["azureEmbeddingModelDeploymentName"],
        openai_api_version=config["azureEmbeddingModelVersion"],
    )


def initVectorstore(embeddings, db):
    vectorStore = InMemoryVectorStore(embeddings)

    countries = list(db.run(SQL_SELECT_COUNTRIES))
    states = list(db.run(SQL_SELECT_STATES))
    cities = list(db.run(SQL_SELECT_CITIES))
    towns = list(db.run(SQL_SELECT_TOWNS))
    currencies = list(db.run(SQL_SELECT_CURRENCIES))
    dealTypes = list(db.run(SQL_SELECT_DEAL_TYPES))
    propertyTypes = list(db.run(SQL_SELECT_PROPERTY_TYPES))
    orientations = list(db.run(SQL_SELECT_ORIENTATIONS))
    features = list(db.run(SQL_SELECT_FEATURES))

    vectorStore.add_texts(
        countries + states + cities + towns + currencies + dealTypes + propertyTypes + orientations + features
    )

    return vectorStore


def initAgent(model, vectorStore):
    retriever = vectorStore.as_retriever(search_kwargs={"k": 5})

    retrieverTool = create_retriever_tool(
        retriever,
        name="search_proper_nouns",
        description=RETRIEVER_TOOL_DESCRIPTION,
    )

    tools = [retrieverTool]

    return create_react_agent(
        model=model,
        tools=tools,
        response_format=QueryOutput
    )


def initAgenticPromptTemplate():
    return ChatPromptTemplate(
        [
            ("system", SEARCH_SYSTEM_PROMPT_TEMPLATE),
            ("user", SEARCH_USER_PROMPT_TEMPLATE)
        ]
    )
