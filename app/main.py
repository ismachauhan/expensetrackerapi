from fastapi import FastAPI

from app.api.auth import router as auth_router
from app.api.expenses import router as expenses_router
from app.api.analytics import router as analytics_router
from app.api.budgets import router as budgets_router

app = FastAPI(
    title="Expense Tracker API",
    version="1.0.0"
)

app.include_router(auth_router)
app.include_router(expenses_router)
app.include_router(analytics_router)
app.include_router(budgets_router)


@app.get("/")
def home():
    return {"message": "Expense Tracker API"}