from fastapi import HTTPException, status
from sqlalchemy import select
from restaurant.services import BaseService
from restaurant.schemas.book_schema import CreateBook
from restaurant.models.book_model import Books


class BookService(BaseService):
    def __init__(self, db):
        super().__init__(db)

    async def create_book(self, create_book: CreateBook):
        try:
            book_data = Books(**create_book.dict())
            self.db.add(book_data)
            await self.db.commit()
            await self.db.refresh(book_data)
            return book_data
        except Exception as e:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    async def get_book_by_id(self, book_id: str):
        try:
            result = await self.db.get(Books, book_id)
            return result
        except Exception as e:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
