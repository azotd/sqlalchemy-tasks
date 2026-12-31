import datetime

from sqlalchemy import CheckConstraint, Date, Float, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


# BEGIN (write your solution here)
class Base(DeclarativeBase):
    pass


class Book(Base):
    __tablename__ = "books"
    __table_args__ = (
        CheckConstraint("rating >= 0 AND rating <= 10", name="check_rating_range"),
    )

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(256), unique=True, nullable=False)
    author: Mapped[str] = mapped_column(String(128), nullable=False)
    published_date: Mapped[datetime.date] = mapped_column(Date, nullable=False)
    pages: Mapped[int] = mapped_column(nullable=False)
    genre: Mapped[str] = mapped_column(String(64), nullable=False)
    rating: Mapped[float] = mapped_column(Float, nullable=False)
# END