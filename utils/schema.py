from typing import Optional

from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime

class ExpenseCreate(BaseModel):
    description: str
    expense: int= Field(description="Expense amount", gt=0)

class ExpenseResponse(ExpenseCreate):
    id : int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

class ExpenseUpdate(BaseModel):
    description: Optional[str] = None
    expense: Optional[int] = None
