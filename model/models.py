from datetime import date

from sqlalchemy import Integer, String, Date, CheckConstraint
from sqlalchemy.orm import Mapped
from sqlalchemy.testing.schema import mapped_column

from model import Model


class User(Model):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    first_name: Mapped[str] = mapped_column(String(30), nullable=False)
    last_name: Mapped[str] = mapped_column(String(30), nullable=False)
    gender: Mapped[str] = mapped_column(String(15), nullable=False)
    phone: Mapped[str] = mapped_column(String(30), nullable=False, unique=True)
    email: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    dob: Mapped[date] = mapped_column(Date)
    __table_args__ = (
        CheckConstraint(
            "gender IN ('male', 'femail', 'other')",
            name='user_gender_check'
        ),
    )
