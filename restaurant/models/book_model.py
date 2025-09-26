from restaurant.models import (
    BaseModel,
    Base,
    relationship,
    String,
    Integer,
    mapped_column,
    Mapped,
)


class Books(Base, BaseModel):
    __tablename__ = "books"

    title: Mapped[str] = mapped_column(String, nullable=False)
    author: Mapped[str] = mapped_column(String, nullable=False)
    isbn: Mapped[str] = mapped_column(String, nullable=False)
    publisher_id: Mapped[str] = mapped_column(String, nullable=False)
    categories_id: Mapped[str] = mapped_column(String, nullable=False)
    year_published: Mapped[int] = mapped_column(Integer)
    copies_available: Mapped[int] = mapped_column(Integer, nullable=False)

    reviews: Mapped[list["Reviews"]] = relationship("Reviews", back_populates="book")
