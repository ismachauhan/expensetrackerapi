from datetime import date, datetime
from decimal import Decimal
from pydantic import BaseModel, Field, ConfigDict


class BudgetCreate(BaseModel):
    category: str = Field(..., min_length=1, max_length=100)
    amount: Decimal = Field(..., gt=0, max_digits=10, decimal_places=2)
    month: date


class BudgetUpdate(BaseModel):
    amount: Decimal = Field(..., gt=0, max_digits=10, decimal_places=2)


class BudgetResponse(BaseModel):
    id: int
    user_id: int
    category: str
    amount: Decimal
    month: date
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)