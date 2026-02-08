from fastapi import Request, Depends

from Business.Services.searchService import SearchService


def getAIDBDep(request: Request):
    return request.app.state.aiDB


def getAgentDep(request: Request):
    return request.app.state.agent


def getModelDep(request: Request):
    return request.app.state.model


def getSearchServiceDep(aiDB=Depends(getAIDBDep), agent=Depends(getAgentDep), model=Depends(getModelDep)):
    return SearchService(aiDB, agent, model)
