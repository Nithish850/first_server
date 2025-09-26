from restaurant.models import (
    mapped_column,
    Mapped,
    relationship,
    String,
    BaseModel,
    Base,
    Text,
    Integer,
    ForeignKey,
)


class Reviews(Base, BaseModel):
    """review model"""

    __tablename__ = "reviews"

    content: Mapped[str] = mapped_column(Text)
    rating: Mapped[int] = mapped_column(Integer)
    book_id: Mapped[str] = mapped_column(String, ForeignKey("books.id"))
    user_id: Mapped[str] = mapped_column(String, ForeignKey("users.id"))

    book: Mapped["Books"] = relationship("Books", back_populates="reviews")
    user: Mapped["Users"] = relationship("Users", back_populates="reviews")
