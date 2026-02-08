from fastapi import Request, Depends

from Business.Services.chatService import ChatService


def getModelDep(request: Request):
    return request.app.state.model


def getChatServiceDep(model=Depends(getModelDep)):
    return ChatService(model)
