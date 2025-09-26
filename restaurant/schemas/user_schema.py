from pydantic import BaseModel, Field
from typing import List, Optional


class FavoriteBook(BaseModel):
    id: str = Field(..., examples=["6769be7156ca61f944fa3f90"])
    name: str = Field(..., examples=["john_doe"])


class CreateUser(BaseModel):
    user_name: str = Field(..., examples=["john_doe"])
    email: str = Field(..., examples=["john_doe@example.com"])
    full_name: str = Field(..., examples=["John Doe"])
    phone: str = Field(..., examples=["1234567890"])
    gender: str = Field(..., examples=["male"])


class UpdateUser(BaseModel):
    user_name: Optional[str] = Field(None, examples=["john_doe"])
    full_name: Optional[str] = Field(None, examples=["John Doe"])
    phone: Optional[str] = Field(..., examples=["1234567890"])
    gender: Optional[str] = Field(..., examples=["male"])


class UserResponse(BaseModel):
    id: str = Field(..., examples=["6769be7156ca61f944fa3f90"])
    username: str = Field(..., examples=["john_doe"])
    email: str = Field(..., examples=["john_doe@example.com"])
    full_name: str = Field(..., examples=["John Doe"])
    # favorite_book: Optional[FavoriteBook]


class AddFavoriteBookResponse(BaseModel):
    username: str = Field(..., examples=["john_doe"])
    email: str = Field(..., examples=["john_doe@example.com"])
    full_name: str = Field(..., examples=["John Doe"])
    password: str = Field(..., examples=["strongpassword123"])
    favorite_book: Optional[List[FavoriteBook]] = None
