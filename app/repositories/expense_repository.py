from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.expense import Expense
from app.schemas.expense import ExpenseCreate

from datetime import date



def create_expense(db: Session, expense_data: ExpenseCreate, user_id: int):
    expense = Expense(
        **expense_data.model_dump(),
        user_id=user_id
    )
    db.add(expense)
    db.commit()
    db.refresh(expense)
    return expense


def get_all_expenses(
    db: Session,
    user_id: int,
    search: str | None = None,
    category: str | None = None,
    date_from=None,
    date_to=None,
    sort_by: str = "date",
    sort_order: str = "desc",
    skip: int = 0,
    limit: int = 10,
):
    query = db.query(Expense).filter(Expense.user_id == user_id)

    if search:
        query = query.filter(Expense.title.ilike(f"%{search}%"))

    if category:
        query = query.filter(Expense.category.ilike(category))

    if date_from:
        query = query.filter(Expense.expense_date >= date_from)

    if date_to:
        query = query.filter(Expense.expense_date <= date_to)

    total = query.count()

    sort_columns = {
        "date": Expense.expense_date,
        "amount": Expense.amount,
        "title": Expense.title,
    }

    column = sort_columns[sort_by]
    query = query.order_by(
        column.asc() if sort_order == "asc" else column.desc()
    )

    expenses = query.offset(skip).limit(limit).all()

    return expenses, total

def get_expense_by_id(db: Session, expense_id: int, user_id: int):
    return (
        db.query(Expense)
        .filter(
            Expense.id == expense_id,
            Expense.user_id == user_id
        )
        .first()
    )


def update_expense(db: Session, expense: Expense, update_data: dict):
    for key, value in update_data.items():
        setattr(expense, key, value)

    db.commit()
    db.refresh(expense)
    return expense


def delete_expense(db: Session, expense: Expense):
    db.delete(expense)
    db.commit()

def get_expense_analytics(db, user_id: int):
    total_expenses = db.query(func.count(Expense.id)).filter(
        Expense.user_id == user_id
    ).scalar()

    total_spending = db.query(func.sum(Expense.amount)).filter(
        Expense.user_id == user_id
    ).scalar() or 0

    average_expense = db.query(func.avg(Expense.amount)).filter(
        Expense.user_id == user_id
    ).scalar() or 0

    highest_expense = db.query(func.max(Expense.amount)).filter(
        Expense.user_id == user_id
    ).scalar() or 0

    category_breakdown = (
        db.query(
            Expense.category,
            func.sum(Expense.amount).label("total")
        )
        .filter(Expense.user_id == user_id)
        .group_by(Expense.category)
        .all()
    )

    monthly_spending = (
        db.query(
            func.to_char(Expense.expense_date, 'YYYY-MM').label("month"),
            func.sum(Expense.amount).label("total")
        )
        .filter(Expense.user_id == user_id)
        .group_by("month")
        .order_by("month")
        .all()
    )

    return {
        "total_expenses": total_expenses,
        "total_spending": total_spending,
        "average_expense": average_expense,
        "highest_expense": highest_expense,
        "category_breakdown": [
            {"category": category, "total": total}
            for category, total in category_breakdown
        ],
        "monthly_spending": [
            {"month": month, "total": total}
            for month, total in monthly_spending
        ]
    }