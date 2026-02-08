from fastapi import Depends, Request

from Business.Services.propertyService import PropertyService
from Repo.propertyRepository import PropertyRepository


def getDbSessionDep(request: Request):
    return request.app.state.dbSessionMaker


def getPropertyRepoDep(dbSessionMaker=Depends(getDbSessionDep)):
    return PropertyRepository(dbSessionMaker)


def getPropertyServiceDep(propertyRepo=Depends(getPropertyRepoDep)):
    return PropertyService(propertyRepo)
