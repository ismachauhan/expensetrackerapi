from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from datetime import date
from typing import Literal
from fastapi import Query
from app.schemas.expense import ExpenseListResponse

from app.database.session import get_db
from app.models.user import User
from app.schemas.expense import (
    ExpenseCreate,
    ExpenseUpdate,
    ExpenseResponse
)
from app.services import expense_service
from app.utils.dependencies import get_current_user
from datetime import date
from typing import Literal
from fastapi import Query
from app.schemas.expense import ExpenseListResponse

router = APIRouter(
    prefix="/expenses",
    tags=["Expenses"]
)


@router.post(
    "/",
    response_model=ExpenseResponse,
    status_code=status.HTTP_201_CREATED
)
def create_expense(
    expense_data: ExpenseCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return expense_service.create_new_expense(
        db, expense_data, current_user.id
    )

@router.get("/", response_model=ExpenseListResponse)
def get_expenses(
    search: str | None = None,
    category: str | None = None,
    date_from: date | None = None,
    date_to: date | None = None,
    sort_by: Literal["date", "amount", "title"] = "date",
    sort_order: Literal["asc", "desc"] = "desc",
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return expense_service.list_expenses(
        db=db,
        user_id=current_user.id,
        search=search,
        category=category,
        date_from=date_from,
        date_to=date_to,
        sort_by=sort_by,
        sort_order=sort_order,
        skip=skip,
        limit=limit,
    )

@router.patch("/{expense_id}", response_model=ExpenseResponse)
def update_expense(
    expense_id: int,
    update_data: ExpenseUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return expense_service.edit_expense(
        db, expense_id, current_user.id, update_data
    )


@router.delete("/{expense_id}")
def delete_expense(
    expense_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return expense_service.remove_expense(
        db, expense_id, current_user.id
    )