from datetime import datetime

from sqlalchemy.engine import default

from db import base
from sqlalchemy import Column, Integer, Float, String, DateTime



class PersonalExpense(base):
    __tablename__ = "expense"

    id = Column(Integer, autoincrement= True, primary_key= True)
    expense = Column(Integer)
    description = Column(String(100))
    created_at=Column(DateTime,default=datetime.now())