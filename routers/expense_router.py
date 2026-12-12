
from fastapi import APIRouter, status, HTTPException
from typing import List

from utils.schema import ExpenseCreate, ExpenseResponse, ExpenseUpdate
from service.expense_service import ExpenseService

router = APIRouter(prefix="/expense", tags=["Expense"])


@router.get("", status_code=status.HTTP_200_OK)
def get_all_expense():
    service = ExpenseService()
    return service.get_all_expense()


@router.post( "",status_code=status.HTTP_201_CREATED)
def add_expense(expense: ExpenseCreate):
    service = ExpenseService()
    service.add_expense(expense)


# @router.put("/{id}",status_code=status.HTTP_202_ACCEPTED)
# def update_expense(id: int, expense: ExpenseCreate):
#     service = ExpenseService()
#     service.update_expense(id, expense)
#
@router.patch("/{id}", status_code=status.HTTP_202_ACCEPTED)
def update_expense(id: int, expense_update: ExpenseUpdate):
    service = ExpenseService()
    update_expense = service.update_expense(id, expense_update)

    return update_expense
@router.get("/largest")
def get_largest_expense():
    service = ExpenseService()
    result = service.get_largest_expense()

    if result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No expenses found"
        )
    return result

@router.get("/total", status_code=status.HTTP_200_OK)
def get_total_expense():
    service = ExpenseService()
    return {
        "total_expense": service.get_total_expense()
    }

@router.get("/{id}", status_code= status.HTTP_200_OK)
def get_expense_by_id(id: int):
    service = ExpenseService()
    result = service.get_expense_by_id(id)
    return result

@router.delete("/{id}", status_code=status.HTTP_200_OK)
def delete_expense(id: int):
    service = ExpenseService()
    service.delete_expense(id)






