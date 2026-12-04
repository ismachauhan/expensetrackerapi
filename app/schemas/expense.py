from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class ExpenseCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=150)
    amount: Decimal = Field(..., gt=0, max_digits=10, decimal_places=2)
    category: str = Field(..., min_length=1, max_length=100)
    description: str | None = None
    expense_date: date = Field(default_factory=date.today)


class ExpenseUpdate(BaseModel):
    title: str | None = Field(None, min_length=1, max_length=150)
    amount: Decimal | None = Field(
        None, gt=0, max_digits=10, decimal_places=2
    )
    category: str | None = Field(None, min_length=1, max_length=100)
    description: str | None = None
    expense_date: date | None = None


class ExpenseResponse(BaseModel):
    id: int
    title: str
    amount: Decimal
    category: str
    description: str | None
    expense_date: date
    created_at: datetime
    user_id: int

    model_config = ConfigDict(from_attributes=True)

class ExpenseListResponse(BaseModel):
    items: list[ExpenseResponse]
    total: int
    skip: int
    limit: int

class ExpenseListResponse(BaseModel):
    items: list[ExpenseResponse]
    total: int
    skip: int
    limit: int