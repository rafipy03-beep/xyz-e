from db import session_local
from model.expense_model import PersonalExpense
from sqlalchemy import func

class ExpenseRepository:
    def __init__(self):
        self.connection = session_local()

    def add_expense(self, expense: PersonalExpense):
        self.connection.add(expense)
        self.connection.commit()

    def update_expense(self,id:int, data:dict):
        exiting_data= self.connection.query(PersonalExpense).filter(PersonalExpense.id == id).first()
        if exiting_data:
            for key,value in data.items():
                setattr(exiting_data,key,value)
            # self.connection.merge(expense)
            self.connection.commit()
            self.connection.flush()
            self.connection.refresh(exiting_data)
            return exiting_data
        else:
            return exiting_data



    def get_expense_by_id(self, id: int):
        return self.connection.query(PersonalExpense).filter(PersonalExpense.id == id).first()

    def delete_expense(self, id: int):
        self.connection.query(PersonalExpense).filter(PersonalExpense.id == id).delete()
        self.connection.commit()

    def get_largest_expense(self):
        expense = (
        self.connection.query(PersonalExpense)
        .order_by(PersonalExpense.expense.desc())
        .first())
        return expense


    def get_all_expense(self):
        return self.connection.query(PersonalExpense).all()

    def get_total_expense(self):
        total = self.connection.query(
            func.sum(PersonalExpense.expense)
        ).scalar()

        return total or 0.0
