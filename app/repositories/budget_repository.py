from datetime import date
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.budget import Budget
from app.models.expense import Expense


def create_budget(db: Session, data, user_id: int):
    budget = Budget(**data.model_dump(), user_id=user_id)
    db.add(budget)
    db.commit()
    db.refresh(budget)
    return budget


def get_budget_by_id(db: Session, budget_id: int, user_id: int):
    return db.query(Budget).filter(
        Budget.id == budget_id,
        Budget.user_id == user_id
    ).first()


def get_all_budgets(db: Session, user_id: int):
    return db.query(Budget).filter(
        Budget.user_id == user_id
    ).order_by(Budget.month.desc()).all()


def get_budget_by_category_month(
    db: Session, user_id: int, category: str, month: date
):
    return db.query(Budget).filter(
        Budget.user_id == user_id,
        Budget.category.ilike(category),
        Budget.month == month
    ).first()


def update_budget(db: Session, budget: Budget, amount):
    budget.amount = amount
    db.commit()
    db.refresh(budget)
    return budget


def delete_budget(db: Session, budget: Budget):
    db.delete(budget)
    db.commit()


def get_budget_spending(db: Session, user_id: int, budget: Budget):
    from calendar import monthrange

    start_date = budget.month
    last_day = monthrange(start_date.year, start_date.month)[1]
    end_date = date(start_date.year, start_date.month, last_day)

    return db.query(func.sum(Expense.amount)).filter(
        Expense.user_id == user_id,
        Expense.category.ilike(budget.category),
        Expense.expense_date >= start_date,
        Expense.expense_date <= end_date
    ).scalar() or 0