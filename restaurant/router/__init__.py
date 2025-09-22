"""Router module for restaurant-related endpoints."""

from .restaurant_router import restaurant_router
from .auth_router import auth_router

__all__ = ["restaurant_router", "auth_router"]
