"""Main application file for the restaurant service."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from restaurant.router import auth_router
from restaurant.router.book_router import book_router
from restaurant.router.user_router import user_router
from restaurant.router.review_router import review_router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
)

app.include_router(auth_router, prefix="/auth", tags=["auth"])
app.include_router(book_router)
app.include_router(user_router)
app.include_router(review_router)


@app.get("/")
def read_root():
    """Root endpoint"""
    return {"Hello": "World"}
