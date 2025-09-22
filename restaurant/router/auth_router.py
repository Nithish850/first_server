"""Authentication router module"""

from fastapi import APIRouter
from fastapi.responses import RedirectResponse
from dotenv import load_dotenv
import os
from restaurant.services.auth_service import AuthService

load_dotenv()

GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
GOOGLE_REDIRECT_URI = os.getenv("GOOGLE_REDIRECT_URI")

auth_router = APIRouter()
auth_service = AuthService()


@auth_router.post("/login")
async def login():
    """Login endpoint"""
    return {"message": "Login endpoint"}


@auth_router.post("/signup")
async def signup():
    """Signup endpoint"""
    return {"message": "Signup endpoint"}


@auth_router.get("/google_login")
async def google_login():
    """Google login endpoint"""
    return RedirectResponse(
        "https://accounts.google.com/o/oauth2/v2/auth"
        "?response_type=code"
        f"&client_id={GOOGLE_CLIENT_ID}"
        f"&redirect_uri={GOOGLE_REDIRECT_URI}"
        "&scope=openid%20email%20profile"
        "&access_type=offline"
        "&prompt=consent"
    )


@auth_router.get("/google_callback")
async def google_callback(code: str):
    """Google callback endpoint"""
    print(f"Authorization code: {code}")
    if await auth_service.google_token_verification(code):
        return RedirectResponse("http://localhost:4100/restaurants/")
    else:
        return RedirectResponse("http://localhost:4100/login")
