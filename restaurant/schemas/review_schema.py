from pydantic import BaseModel, Field
from typing import Optional


class CreateReview(BaseModel):
    content: str = Field(..., examples=["An exceptional novel with rich storytelling."])
    rating: int = Field(..., examples=[4])


class ReviewResponse(BaseModel):
    id: str = Field(..., examples=["68d11d671e68f10332296daa"])
    book_id: str = Field(..., examples=["68d11d671e68f10332296daa"])
    content: str = Field(..., examples=["An exceptional novel with rich storytelling."])
    rating: int = Field(..., examples=[4])
    user_id: str = Field(..., examples=["68d11d671e68f10332296daa"])


class UpdateReview(BaseModel):
    content: Optional[str] = Field(
        None, examples=["An exceptional novel with rich storytelling."]
    )
    rating: Optional[int] = Field(None, examples=[4])
    user_id: str = Field(..., examples=["68d11d671e68f10332296daa"])


class Detail(BaseModel):
    id: str = Field(..., examples=["68d11d671e68f10332296daa"])
    name: str = Field(..., examples=["jon doh"])


class DetailedReviewResponse(BaseModel):
    id: str = Field(..., examples=["68d11d671e68f10332296daa"])
    # book_id: str = Field(..., examples=["68d11d671e68f10332296daa"])
    content: str = Field(..., examples=["An exceptional novel with rich storytelling."])
    rating: int = Field(..., examples=[4])
    # user_id: str = Field(..., examples=["68d11d671e68f10332296daa"])
    created_by: Detail
    book_id: Detail
    # review_details: Optional[any] = None


class AddComment(BaseModel):
    comment: str = Field(..., examples=["An exceptional novel with rich storytelling."])
    user_id: str = Field(..., examples=["68d11d671e68f10332296daa"])
    review_id: str = Field(..., examples=["68d11d671e68f10332296daa"])


class CommentResponse(BaseModel):
    id: str = Field(..., examples=["68d11d671e68f10332296daa"])
    comment: str = Field(..., examples=["An exceptional novel with rich storytelling."])
    user_id: str = Field(..., examples=["68d11d671e68f10332296daa"])
    review_id: str = Field(..., examples=["68d11d671e68f10332296daa"])
