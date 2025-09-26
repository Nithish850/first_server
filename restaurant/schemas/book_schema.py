from pydantic import BaseModel, Field
from typing import Optional, List


class CreateBook(BaseModel):
    title: str = Field(..., examples=["The Great Gatsby"])
    author: str = Field(..., examples=["F. Scott Fitzgerald"])
    isbn: str = Field(..., examples=["1234567890123"])
    publisher_id: str = Field(..., examples=["1234567890123"])
    categories_id: str = Field(..., examples=["1234567890123"])
    year_published: int = Field(..., examples=[1925])
    copies_available: int = Field(..., examples=[5])  


class UpdateBook(BaseModel):
    title: Optional[str] = Field(None, examples=["The Great Gatsby"])
    author: Optional[str] = Field(None, examples=["F. Scott Fitzgerald"])
    isbn: Optional[str] = Field(None, examples=["1234567890123"])
    publisher_id: Optional[str] = Field(None, examples=["1234567890123"])
    categories_id: str = Field(None, examples=["1234567890123"])
    year_published: Optional[int] = Field(None, examples=[1925])
    copies_available: Optional[int] = Field(None, examples=[5])


class PublisherResponse(BaseModel):
    id: str = Field(..., examples=["1234567890123"])
    name: str = Field(..., examples=["Scribner"])


class CategoriesResponse(BaseModel):
    id: str = Field(..., examples=["1234567890123"])
    name: str = Field(..., examples=["Scribner"])


class BookResponse(BaseModel):
    id: str = Field(..., examples=["6769be7156ca61f944fa3f90"])
    title: str = Field(..., examples=["The Great Gatsby"])
    author: str = Field(..., examples=["F. Scott Fitzgerald"])
    isbn: str = Field(..., examples=["1234567890123"])
    # publisher_id: str = Field(..., examples=["1234567890123"])
    publisher: PublisherResponse
    categories: CategoriesResponse
    year_published: int = Field(..., examples=[1925])
    copies_available: int = Field(..., examples=[5])
    total_reviews: int = Field(..., examples=[5])
