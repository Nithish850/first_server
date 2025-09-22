"""Main application file for the restaurant service."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from restaurant.router import restaurant_router
from restaurant.router import auth_router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
)

app.include_router(restaurant_router, prefix="/restaurant", tags=["restaurant"])
app.include_router(auth_router, prefix="/auth", tags=["auth"])


@app.get("/")
def read_root():
    """Root endpoint"""
    return {"Hello": "World"}
