import datetime
from decimal import Decimal
from typing import Optional
from pydantic import field_serializer
from sqlalchemy import Column, DateTime, Numeric
from sqlmodel import Field, func

from .base import Base


class CalcResult(Base, table=True):
    __tablename__ = "calc_results"

    id: Optional[int] = Field(
        default=None,
        primary_key=True
    )

    total_cost_rub: Optional[float] = Field(
        sa_column=Column(Numeric(precision=12, scale=2), nullable=True)
    )
    created_at: datetime.datetime = Field(
        default_factory=func.now,
        sa_column=Column(DateTime(timezone=False), server_default=func.now())
    )

    @field_serializer("total_cost_rub") # Преобразование Decimal в float
    def serialize_total_cost(self, value):
        if isinstance(value, Decimal):
            return float(value)
        return value
