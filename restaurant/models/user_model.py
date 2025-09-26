from restaurant.models import (
    Base,
    BaseModel,
    Mapped,
    mapped_column,
    String,
    relationship,
)


class Users(Base, BaseModel):
    """user model"""

    __tablename__ = "users"

    full_name: Mapped[str] = mapped_column(String)
    user_name: Mapped[str] = mapped_column(String)
    email: Mapped[str] = mapped_column(String)
    phone: Mapped[str] = mapped_column(String(10))
    gender: Mapped[str] = mapped_column(String)

    reviews: Mapped[list["Reviews"]] = relationship("Reviews", back_populates="user")
