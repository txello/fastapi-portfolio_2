from pydantic import ConfigDict
from sqlmodel import SQLModel

class Base(SQLModel):
    model_config = ConfigDict(
        arbitrary_types_allowed=True,
        from_attributes=True,
    )

from .calc_results import CalcResult # noqa: E402, F401
