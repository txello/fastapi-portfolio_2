from typing import Annotated
from fastapi import APIRouter, Depends
from sqlmodel.ext.asyncio.session import AsyncSession

from db.depends import get_session
from schemas.calc import CalcResultLast10GetResponse, MaterialsPostResponse, MaterialsPostRequest
from services.materials import MaterialsService


router = APIRouter(
    prefix="/materials",
    tags=["Материалы"]
)


@router.post(
    "/",
    response_model=MaterialsPostResponse
)
async def materials_post(
    model: MaterialsPostRequest,
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Post запрос на получение `total_cost_rub` из списка материалов.

    Args:
        model (MaterialsPostRequest): Модель запроса с материалами.

    Returns:
        MaterialsPostResponse: Модель ответа с общей стоимостью.
    """
    service = MaterialsService(db)
    calc_result = await service.create_calc_result_from_materials(model.materials)

    return {
        "total_cost_rub": calc_result.total_cost_rub
    }


@router.get(
    "/last",
    response_model=CalcResultLast10GetResponse
)
async def get_last_10_results(
    db: Annotated[AsyncSession, Depends(get_session)],
):
    """Получает последние 10 результатов расчётов.

    Returns:
        CalcResultLast10GetResponse: Последние 10 результатов расчётов.
    """
    service = MaterialsService(db)
    results = await service.get_last_10_results()

    return {"results": results}
