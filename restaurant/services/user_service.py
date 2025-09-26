from fastapi import HTTPException, status
from sqlalchemy import insert, select, update
from restaurant.services import BaseService
from restaurant.schemas.user_schema import CreateUser, UpdateUser
from restaurant.models.user_model import Users


class UserService(BaseService):
    def __init__(self, db):
        super().__init__(db)

    async def create_user(self, create_user: CreateUser):
        """create_user"""
        try:
            existing_user = await self.db.execute(
                select(Users).where(Users.email == create_user.email).limit(1)
            )
            if existing_user.scalar_one_or_none():
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT, detail="user already present"
                )
            user_data = insert(Users).values(**create_user.dict()).returning(Users)
            result = await self.db.execute(user_data)
            await self.db.commit()
            return result.scalar_one()
        except Exception as e:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    async def update_user(self, update_user: UpdateUser, user_id: str):
        """update_user"""
        try:
            stmt = (
                update(Users)
                .where(Users.id == user_id)
                .values(**update_user.dict())
                .returning(Users)
            )
            update_user = await self.db.execute(stmt)
            await self.db.commit()
            result = update_user.scalar_one_or_none()
            if not result:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=f"User with id {user_id} not found",
                )
            return result
        except Exception as e:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
