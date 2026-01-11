from http.client import HTTPException

from fastapi import FastAPI
from datetime import date
from pydantic import BaseModel
from typing import List
import db_helper
import logging

logger = logging.getLogger(__name__)

class Expense(BaseModel):
    amount: float
    category: str
    notes: str

class DateRange(BaseModel):
    start_date: date
    end_date: date

app = FastAPI()

@app.get("/expenses/{expense_date}", response_model=List[Expense])
def get_expenses(expense_date: date):
    expenses = db_helper.fetch_expenses_for_date(expense_date)
    return expenses


@app.post("/expenses/{expense_date}")
def upsert_expense(expense_date: date, expenses: List[Expense]):
    db_helper.delete_expenses_for_date(expense_date)
    for expense in expenses:
        db_helper.insert_expense(expense_date, expense.amount, expense.category, expense.notes)
    db_helper.fetch_expenses_for_date(expense_date)

@app.post("/analytics/")
def get_analytics(date_range: DateRange):
    expense_summary = db_helper.fetch_expenses_summary(date_range.start_date, date_range.end_date)
    if expense_summary is None:
        raise HTTPException(status_code=404, detail="No expenses found")

    total = sum(row['total'] for row in expense_summary)
    breakdown = {}

    for row in expense_summary:
        percentage = (row['total']/total)*100 if total !=0 else 0
        breakdown[row['category']] = {
            "total": row['total'],
            "percentage": percentage,
        }
    return breakdown

