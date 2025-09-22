import httpx
from dotenv import load_dotenv
import os

load_dotenv()


class AuthService:
    """Authentication service class"""

    async def google_token_verification(self, code: str) -> bool:
        """Verify Google token"""
        data = {
            "client_id": os.getenv("GOOGLE_CLIENT_ID"),
            "client_secret": os.getenv("GOOGLE_CLIENT_SECRET"),
            "code": code,
            "grant_type": "authorization_code",
            "redirect_uri": os.getenv("GOOGLE_REDIRECT_URI"),
        }

        async with httpx.AsyncClient() as client:
            token_response = await client.post(
                "https://oauth2.googleapis.com/token", data=data
            )
            token_response = token_response.json()

        if "error" in token_response:
            print(f"Error in token response: {token_response['error']}")
            return False

        print(f"Token response: {token_response}")

        async with httpx.AsyncClient() as client:
            user_info_response = await client.get(
                "https://www.googleapis.com/oauth2/v1/userinfo",
                params={"access_token": token_response["access_token"]},
            )
            user_info_response = user_info_response.json()

        if "error" in user_info_response:
            print(f"Error in user info response: {user_info_response['error']}")
            return False

        print(f"User info response: {user_info_response}")
        return True
