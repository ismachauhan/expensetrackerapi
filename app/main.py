from fastapi import FastAPI

from app.api.auth import router as auth_router
from app.api.expenses import router as expenses_router

app = FastAPI(
    title="Expense Tracker API",
    version="1.0.0"
)

app.include_router(auth_router)
app.include_router(expenses_router)


@app.get("/")
def home():
    return {"message": "Expense Tracker API"}