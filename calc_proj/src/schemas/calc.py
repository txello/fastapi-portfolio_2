from typing import List
from pydantic import BaseModel, field_validator

from db.models.base import CalcResult


class Material(BaseModel):
    name: str
    qty: float
    price_rub: float

    @field_validator("name")
    def validate_name(cls, v: str):
        if not v.strip():
            raise ValueError("Имя материала не может быть пустым")
        return v

    @field_validator("qty")
    def validate_qty(cls, v: float):
        if v <= 0:
            raise ValueError("Количество (qty) должно быть положительным числом")
        return v

    @field_validator("price_rub")
    def validate_price(cls, v: float):
        if v < 0:
            raise ValueError("Цена (price_rub) не может быть отрицательной")
        return v


class MaterialsPostRequest(BaseModel):
    materials: List[Material]

    @field_validator("materials")
    def validate_materials_not_empty(cls, v: List[Material]):
        if not v:
            raise ValueError("Список materials не может быть пустым")
        return v


class MaterialsPostResponse(BaseModel):
    total_cost_rub: float


class CalcResultLast10GetResponse(BaseModel):
    results: List[CalcResult]
