from pydantic import BaseModel
from datetime import date

class UserCreate(BaseModel):
    username: str
    monthly_budget: int

class ExpenseCreate(BaseModel):
    user_id: int
    amount: int
    category: str
    description: str
    date: date
