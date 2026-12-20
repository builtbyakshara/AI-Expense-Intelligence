from fastapi import FastAPI, HTTPException
from database import show_expenses, add_expense, get_expense_by_id, delete_expense, show_total, show_category_totals, show_category_expenses, show_amount_expenses, show_filter_expenses
from pydantic import BaseModel, Field
from ollama_test import extract_expense
app=FastAPI()
class Expense(BaseModel):
    item:str = Field(min_length=1)
    amount: float = Field(gt=0)
    category: str = Field(min_length=1)
class ExpenseSentence(BaseModel):
    sentence: str = Field(min_length=1)

@app.post("/expenses/extract")
def extract_expense_from_text(data: ExpenseSentence):
    result=extract_expense(data.sentence)

    if result is None:
        raise HTTPException(status_code=422, detail="AI extraction failed. Please enter the expense manually")
    return result

@app.post("/expenses", status_code=201)
def create_expense(expense:Expense):
    new_id=add_expense(expense.item, expense.amount, expense.category)
    return {
    "id": new_id,
    "item": expense.item,
    "amount": expense.amount,
    "category": expense.category
    }

@app.get("/")
def home():
    return{"message":"Welcome to AI Expense Intelligence"}

@app.get("/health")
def health():
    return{"status":"ok"}

@app.get("/expenses/total")
def get_total():
    result= show_total()
    return {"total": result}

@app.get("/expenses")
def get_category_expense(category: str| None=None, min_amount: int| None=None):
    if category is not None and min_amount is None:
        result=show_category_expenses(category)
        return result
    elif min_amount is not None and category is None:
        results=show_amount_expenses(min_amount)
        return results
    elif category is not None and min_amount is not None:
        results=show_filter_expenses(min_amount,category)
        return results
    else:
        result= show_expenses()
        return result


@app.get("/expenses/{expense_id}")
def get_one_expense(expense_id: int):
    result=get_expense_by_id(expense_id)
    if result is None:
        raise HTTPException(status_code=404, detail="Expense not found")
    return result   

@app.delete("/expenses/{expense_id}")
def remove_expense(expense_id: int):
    result= get_expense_by_id(expense_id)
    if result is None:
        raise HTTPException(status_code=404, detail="Expense not found")
    delete_expense(expense_id)
    return{"message":"Expense deleted successfully"}