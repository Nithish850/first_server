from restaurant.services import (
    BaseService,
    HTTPException,
    status,
    Reviews,
    Books,
    Users,
)
from restaurant.schemas.review_schema import CreateReview
from sqlalchemy import insert, select
from sqlalchemy.orm import joinedload
from sqlalchemy.exc import IntegrityError


class ReviewService(BaseService):
    def __init__(self, db):
        super().__init__(db)

    async def create_review(
        self,
        create_review: CreateReview,
        user_id: str,
        book_id: str,
    ):
        try:
            review_data = await self.db.execute(
                insert(Reviews)
                .values(**create_review.dict(), user_id=user_id, book_id=book_id)
                .returning(Reviews)
            )
            await self.db.commit()
            return review_data.scalar_one_or_none()
        except IntegrityError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Book id or user id invalid",
            )

    async def get_review_by_id(self, review_id: str):
        review_data = await self.db.execute(
            select(Reviews, Books)
            .where(Reviews.id == review_id)
            .join(Books, Reviews.book_id == Books.id)
        )
        review_data = review_data.first()
        if not review_data:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, detail="review not found"
            )
        return {**review_data[0].__dict__, "book_title": review_data[1].title}
