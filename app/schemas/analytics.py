from decimal import Decimal
from pydantic import BaseModel


class CategoryBreakdown(BaseModel):
    category: str
    total: Decimal


class MonthlySpending(BaseModel):
    month: str
    total: Decimal


class ExpenseAnalyticsResponse(BaseModel):
    total_expenses: int
    total_spending: Decimal
    average_expense: Decimal
    highest_expense: Decimal
    category_breakdown: list[CategoryBreakdown]
    monthly_spending: list[MonthlySpending]