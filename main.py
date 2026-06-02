from fastapi import FastAPI

from database import engine
from models import Base

from routers import employees, leaves

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Leave Management System"
)

app.include_router(employees.router)
app.include_router(leaves.router)


@app.get("/")
def home():
    return {
        "message": "Leave Management System API"
    }