import os

import uvicorn
from dotenv import load_dotenv
from fastapi import FastAPI

from Controllers.chatController import router as chatRouter
from Controllers.propertyController import router as propertyRouter
from Controllers.searchController import router as searchRouter
from Core.setup import initAgenticDb, initModel, initEmbeddings, initVectorstore, initAgent, initDBServer

load_dotenv()

config = {
    "dbConnStr": os.getenv("DATABASE_CONNECTION_STRING"),
    "agenticDbConnStr": os.getenv("AGENT_DATABASE_CONNECTION_STRING"),
    "azureOpenAIEndpoint": os.getenv("AZURE_OPENAI_ENDPOINT"),
    "azureLLMModelKey": os.getenv("AZURE_LLM_MODEL_KEY"),
    "azureLLMModelVersion": os.getenv("AZURE_LLM_MODEL_VERSION"),
    "azureLLMModelDeploymentName": os.getenv("AZURE_LLM_MODEL_DEPLOYMENT_NAME"),
    "azureEmbeddingModelKey": os.getenv("AZURE_EMBEDDING_MODEL_KEY"),
    "azureEmbeddingModelVersion": os.getenv("AZURE_EMBEDDING_MODEL_VERSION"),
    "azureEmbeddingModelDeploymentName": os.getenv("AZURE_EMBEDDING_MODEL_DEPLOYMENT_NAME"),
}

app = FastAPI()


@app.on_event("startup")
async def startup_event():
    # Database Setup
    # Base.metadata.create_all(bind=engine)  # only creates tables if not exists
    # Recommended to use alembic for migrations
    # alembic revision --autogenerate -m "<<message>>"
    # alembic -x postMigration=True upgrade head
    # alembic -x postMigrate   (-x is used to run custom scripts, postMigrate is custom prop configured in env.py)

    dbSessionMaker = initDBServer(config["dbConnStr"])

    app.state.dbSessionMaker = dbSessionMaker  # type: ignore
    app.state.config = config  # type: ignore
    app.state.aiDB = initAgenticDb(config)  # type: ignore
    app.state.model = initModel(config)  # type: ignore
    app.state.embeddings = initEmbeddings(config)  # type: ignore
    app.state.vectorStore = initVectorstore(app.state.embeddings, app.state.aiDB)  # type: ignore
    app.state.agent = initAgent(app.state.model, app.state.vectorStore)  # type: ignore
    app.state.adminConnections = {}  # type: ignore


app.include_router(chatRouter)
app.include_router(searchRouter)
app.include_router(propertyRouter)


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
