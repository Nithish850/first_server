from fastapi import APIRouter , HTTPException , Depends , Request
from sqlalchemy.ext.asyncio import AsyncSession
from restaurant.services.user_service import UserService
from restaurant.schemas.user_schema import CreateUser,UpdateUser
from db import get_db


user_router = APIRouter(prefix="/users" , tags=["users"])

def user_service(db:AsyncSession = Depends(get_db)):
    return UserService(db)

@user_router.post("")
async def create_user(request :Request , create_user:CreateUser , service:UserService = Depends(user_service) ): 
    try:
        return await service.create_user(create_user)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@user_router.post("{user_id}")
async def update_user(request :Request ,user_id:str, update_user:UpdateUser , service:UserService = Depends(user_service) ): 
    try:
        return await service.update_user(update_user, user_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))