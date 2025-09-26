from fastapi import APIRouter, HTTPException, Depends, Request
from sqlalchemy.ext.asyncio import AsyncSession
from restaurant.services.book_service import BookService
from restaurant.schemas.book_schema import CreateBook
from db import get_db


book_router = APIRouter(prefix="/books", tags=["books"])


def book_service(db: AsyncSession = Depends(get_db)):
    return BookService(db)


@book_router.post("")
async def create_book(
    request: Request,
    create_book: CreateBook,
    service: BookService = Depends(book_service),
):
    try:
        return await service.create_book(create_book)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@book_router.get("/{book_id}")
async def get_book_by_id(
    request: Request,
    book_id: str,
    service: BookService = Depends(book_service),
):
    try:
        return await service.get_book_by_id(book_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
