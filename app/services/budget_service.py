from datetime import date
from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.repositories import budget_repository


def create_new_budget(db: Session, data, user_id: int):
    if data.month.day != 1:
        raise HTTPException(
            status_code=422,
            detail="Month must be the first day of the month"
        )

    existing = budget_repository.get_budget_by_category_month(
        db, user_id, data.category, data.month
    )

    if existing:
        raise HTTPException(
            status_code=409,
            detail="Budget already exists for this category and month"
        )

    return budget_repository.create_budget(db, data, user_id)


def list_budgets(db: Session, user_id: int):
    return budget_repository.get_all_budgets(db, user_id)


def get_single_budget(db: Session, budget_id: int, user_id: int):
    budget = budget_repository.get_budget_by_id(
        db, budget_id, user_id
    )
    if not budget:
        raise HTTPException(status_code=404, detail="Budget not found")
    return budget


def edit_budget(db: Session, budget_id: int, user_id: int, amount):
    budget = get_single_budget(db, budget_id, user_id)
    return budget_repository.update_budget(db, budget, amount)


def remove_budget(db: Session, budget_id: int, user_id: int):
    budget = get_single_budget(db, budget_id, user_id)
    budget_repository.delete_budget(db, budget)
    return {"message": "Budget deleted successfully"}


def get_budget_status(db: Session, budget_id: int, user_id: int):
    budget = get_single_budget(db, budget_id, user_id)

    spent = budget_repository.get_budget_spending(
        db, user_id, budget
    )

    remaining = budget.amount - spent

    return {
        "budget_id": budget.id,
        "category": budget.category,
        "month": budget.month,
        "budget_amount": budget.amount,
        "spent": spent,
        "remaining": remaining,
        "is_over_budget": spent > budget.amount
    }