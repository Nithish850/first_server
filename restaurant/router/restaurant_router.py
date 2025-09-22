"""Restaurant router module"""

from fastapi import APIRouter

restaurant_router = APIRouter()


@restaurant_router.get("/list")
async def get_restaurant_list():
    """WebSocket endpoint"""

    return {"message": "WebSocket endpoint"}
