from fastapi import FastAPI
from db import base, engine
from model.expense_model import PersonalExpense
from routers.expense_router import router


base.metadata.create_all(bind=engine)
app = FastAPI(title="Expense manager")

app.include_router(router)
