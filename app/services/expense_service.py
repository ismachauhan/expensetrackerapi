from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.repositories import expense_repository
from app.schemas.expense import ExpenseCreate, ExpenseUpdate


def create_new_expense(
    db: Session,
    expense_data: ExpenseCreate,
    user_id: int
):
    return expense_repository.create_expense(
        db, expense_data, user_id
    )

from fastapi import HTTPException

def list_expenses(
    db,
    user_id,
    search=None,
    category=None,
    date_from=None,
    date_to=None,
    sort_by="date",
    sort_order="desc",
    skip=0,
    limit=10,
):
    if date_from and date_to and date_from > date_to:
        raise HTTPException(
            status_code=422,
            detail="date_from cannot be later than date_to",
        )

    expenses, total = expense_repository.get_all_expenses(
        db=db,
        user_id=user_id,
        search=search,
        category=category,
        date_from=date_from,
        date_to=date_to,
        sort_by=sort_by,
        sort_order=sort_order,
        skip=skip,
        limit=limit,
    )

    return {
        "items": expenses,
        "total": total,
        "skip": skip,
        "limit": limit,
    }
    if date_from and date_to and date_from > date_to:
        raise HTTPException(
            status_code=400,
            detail="Start date cannot be after end date"
        )

    expenses, total = expense_repository.get_all_expenses(
        db=db,
        user_id=user_id,
        search=search,
        category=category,
        date_from=date_from,
        date_to=date_to,
        sort_by=sort_by,
        sort_order=sort_order,
        skip=skip,
        limit=limit
    )

    return {
        "items": expenses,
        "total": total,
        "skip": skip,
        "limit": limit
    }


def get_single_expense(
    db: Session,
    expense_id: int,
    user_id: int
):
    expense = expense_repository.get_expense_by_id(
        db, expense_id, user_id
    )

    if expense is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Expense not found"
        )

    return expense


def edit_expense(
    db: Session,
    expense_id: int,
    user_id: int,
    update_data: ExpenseUpdate
):
    expense = get_single_expense(db, expense_id, user_id)
    data = update_data.model_dump(exclude_unset=True)

    for field in ("title", "amount", "category", "expense_date"):
        if field in data and data[field] is None:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=f"{field} cannot be null"
            )

    return expense_repository.update_expense(db, expense, data)


def remove_expense(db: Session, expense_id: int, user_id: int):
    expense = get_single_expense(db, expense_id, user_id)
    expense_repository.delete_expense(db, expense)
    return {"message": "Expense deleted successfully"}