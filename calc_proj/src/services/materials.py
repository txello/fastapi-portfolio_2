# src/services/materials.py
from decimal import Decimal

from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from db.models.base import CalcResult
from schemas.calc import Material


class MaterialsService:
    """Сервисы для работы с материалами и расчётом итоговой стоимости."""

    def __init__(self, db: AsyncSession) -> None:
        self.db = db

    @staticmethod
    def calculate_total_cost_rub(materials: list[Material]) -> Decimal:
        """Вычисляет общую стоимость.

        Args:
            materials (list[Material]): Список материалов.

        Returns:
            Decimal: Общая стоимость.
        """
        total = Decimal("0") # Обязательно, иначе может возникнуть ошибка в математике float

        for material in materials:
            total += Decimal(str(material.qty)) * Decimal(str(material.price_rub))
        return total

    async def create_calc_result_from_materials(
        self,
        materials: list[Material],
    ) -> CalcResult:
        """Вычисляет и сохраняет результат расчёта.

        Args:
            materials (list[Material]): Список материалов.

        Returns:
            CalcResult: Модель результата расчёта.
        """

        total_cost_rub = self.calculate_total_cost_rub(materials)
        calc_result = CalcResult(total_cost_rub=float(total_cost_rub))

        self.db.add(calc_result)
        await self.db.commit()
        await self.db.refresh(calc_result)

        return calc_result

    async def get_last_10_results(self) -> list[CalcResult]:
        query = (
        select(CalcResult)
        .order_by(CalcResult.created_at.desc())
        .limit(10)
        )
        # Или: query = select(text("SELECT * FROM calc_results ORDER BY created_at DESC LIMIT 10"))

        return (await self.db.exec(query)).all()
