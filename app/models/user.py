from sqlalchemy import BigInteger, String, Integer
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)

    telegram_id: Mapped[int] = mapped_column(
        BigInteger,
        unique=True,
        index=True
    )

    full_name: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )

    salary_count: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )

    salary_day_one: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )

    salary_day_two: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )

    salary_amount: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )