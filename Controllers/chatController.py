from fastapi import APIRouter, Depends, status, WebSocket, WebSocketDisconnect

from Business.Dependencies.chatServiceDep import getChatServiceDep
from Business.Dependencies.propertyServiceDep import getPropertyServiceDep
from Business.Models.propertyResponseDto import PropertyResponseDto
from Business.Models.chatRequestDto import ChatRequestDto

router = APIRouter(prefix='/chat', tags=['chat'])

propertyCache: dict[str, PropertyResponseDto] = {}


@router.websocket("/chat/user")
async def userChatAsync(websocket: WebSocket,
                        chatService=Depends(getChatServiceDep),
                        propertyService=Depends(getPropertyServiceDep)):
    try:
        await websocket.accept()
        while True:
            data = await websocket.receive_json()
            requestObj = ChatRequestDto(**data)

            if requestObj.threadId not in propertyCache:
                propertyDetail = await propertyService.getPropertyDetailById(requestObj.propertyId)
                propertyCache[requestObj.threadId] = propertyDetail
            else:
                propertyDetail = propertyCache[requestObj.threadId]

            async for event in chatService.executeChatWorkflowAsync(requestObj.message,
                                                                    requestObj.threadId,
                                                                    propertyDetail):
                for value in event.values():
                    content = value["messages"][-1].content
                    await websocket.send_text(content)

    except WebSocketDisconnect:
        print("User disconnected")
    except Exception as e:
        print(e)  # todo logging
        await websocket.send_json({"error": "Oops! My artificial brain malfunctioned....."})
