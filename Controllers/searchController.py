from typing import List

from fastapi import APIRouter, Depends, status
from starlette.responses import JSONResponse

from Business.Dependencies.searchServiceDep import getSearchServiceDep
from Business.Models.searchRequestDto import SearchRequestDto
from Business.Models.searchResponseDto import SearchResponseDto

router = APIRouter(prefix='/search', tags=['search'])


@router.post(
    "/search",
    response_model=List[SearchResponseDto],
    status_code=status.HTTP_200_OK,
    responses={
        400: {"description": "Bad Request", "content": {"application/json": {}}},
        500: {"description": "Internal Server Error", "content": {"application/json": {}}},
    }
)
async def searchAsync(request: SearchRequestDto, searchService=Depends(getSearchServiceDep)):
    try:
        if not request.userQuery:
            return JSONResponse({"error": "Question??? I can't read minds... yet!"}, status_code=400)
        return await searchService.executeAgenticWorkflowAsync(request.userQuery)
    except Exception as e:
        print(e)
        errResponse = {"error": "Oops! My artificial brain malfunctioned....."}
        return JSONResponse(errResponse, status_code=500)
