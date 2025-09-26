from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status
from .auth_service import AuthService
from restaurant.models.review_model import Reviews
from restaurant.models.book_model import Books
from restaurant.models.user_model import Users

__all__ = ["AuthService"]


class BaseService:
    def __init__(self, db: AsyncSession):
        self.db = db
