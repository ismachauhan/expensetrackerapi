from sqlalchemy.orm import Session
from app.repositories.expense_repository import get_expense_analytics


def get_user_analytics(db: Session, user_id: int):
    return get_expense_analytics(db, user_id)