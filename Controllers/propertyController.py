from typing import List

from fastapi import APIRouter, Depends, status
from starlette.responses import JSONResponse

from Business.Dependencies.propertyServiceDep import getPropertyServiceDep
from Business.Models.propertyResponseDto import PropertyResponseDto

router = APIRouter(prefix='/properties', tags=['properties'])


@router.post(
    "/",
    response_model=List[PropertyResponseDto],
    status_code=status.HTTP_200_OK,
    responses={500: {"description": "Internal Server Error", "content": {"application/json": {}}}}
)
async def getPropertiesAsync(propertyService=Depends(getPropertyServiceDep)):
    try:
        return await propertyService.getAllProperties()
    except Exception as e:
        print(e)
        errResponse = {"error": "Something went wrong....."}
        return JSONResponse(errResponse, status_code=500)


@router.get(
    "/{propertyId}",
    response_model=PropertyResponseDto,
    status_code=status.HTTP_200_OK,
    responses={
        404: {"description": "Property not found"},
        500: {"description": "Internal Server Error", "content": {"application/json": {}}}
    }
)
async def getPropertyByIdAsync(propertyId: int, propertyService=Depends(getPropertyServiceDep)):
    try:
        result = await propertyService.getPropertyDetailById(propertyId)
        if not result:
            return JSONResponse({"error": "Property not found"}, status_code=404)
        return result
    except Exception as e:
        print(e)
        errResponse = {"error": "Something went wrong....."}
        return JSONResponse(errResponse, status_code=500)
