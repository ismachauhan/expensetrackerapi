from fastapi import FastAPI

from app.database.connection import Base, engine

# Import the model so SQLAlchemy knows it exists
from app.models.user import User

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Expense Tracker API is running!"}


Base.metadata.create_all(bind=engine)