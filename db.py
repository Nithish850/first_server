"""Database module for restaurant application."""

from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_async_engine(DATABASE_URL, echo=True)

session_local = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


async def get_db():
    """Get database session"""
    async with session_local() as session:
        yield session
