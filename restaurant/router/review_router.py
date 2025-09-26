from fastapi import APIRouter, HTTPException, Depends, Request
from sqlalchemy.ext.asyncio import AsyncSession
from restaurant.services.review_service import ReviewService
from restaurant.schemas.review_schema import CreateReview
from db import get_db


review_router = APIRouter(prefix="/review", tags=["reviews"])


def review_service(db: AsyncSession = Depends(get_db)):
    return ReviewService(db)


@review_router.post("/{book_id}/user/{user_id}")
async def create_review(
    request: Request,
    create_review: CreateReview,
    user_id: str,
    book_id: str,
    service: ReviewService = Depends(review_service),
):
    try:
        return await service.create_review(create_review, user_id, book_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@review_router.get("/{review_id}")
async def get_review_by_id(
    request: Request,
    review_id: str,
    service: ReviewService = Depends(review_service),
):
    try:
        return await service.get_review_by_id(review_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
