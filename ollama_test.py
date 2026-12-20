import requests
import json
from pydantic import BaseModel, ValidationError, Field
from typing import Literal
import re
from database import show_category_totals
url= "http://localhost:11434/api/generate"

class ExtractedExpense(BaseModel):
    item:str = Field(min_length=1)
    amount:float = Field(gt=0)
    category:Literal["food","shopping","transport","bills","health","other"]

def extract_expense(user_input):

    matches= re.findall(r"-?\d+(?:\.\d+)?", user_input)
    if len(matches)>1:
        print("Multiple numbers found. manual confirmation required.")
        return None

    if not matches:
        print("No amount found. Please enter your expense manually")
        return None

    original_amount=float(matches[0])
    if original_amount <=0:
        return None

    data = {
        "model": "llama3.2:1b",
        "prompt": f"""
        Extract one expense from the user's sentence.

        Rules:
        - item: short lowercase name of the purchased item or service.
        - Do not include unnecessary words in the item.
        - amount: exact number from the sentence.
        - category: choose only one of the categories below.

        Categories:
        food: meals, groceries, snacks, drinks
        shopping: clothes, stationery, electronics, accessories
        transport: fuel, taxi, public transportation, parking
        bills: rent, electricity, water, internet, phone bills
        health: medicine, doctors, dental care, medical supplies
        other: donations, entertainment, and remaining expenses

        Examples:

        Sentence: I bought tea for $4
        Output: {{"item": "tea", "amount": 4, "category": "food"}}

        Sentence: Purchased a jacket for $50
        Output: {{"item": "jacket", "amount": 50, "category": "shopping"}}

        Sentence: Paid $15 for a prescription
        Output: {{"item": "prescription", "amount": 15, "category": "health"}}

        User sentence: {user_input}

        Return only the JSON object.
        """,
    "stream": False,
    "format": ExtractedExpense.model_json_schema(),
    "options": {
        "temperature": 0
    }
}

    for attempt in range(3):
        print("Attempt:", attempt+1)

        try:
            response=requests.post(url,json=data, timeout=30)
            response.raise_for_status()

            print(response.status_code)  

            result= response.json()
            expense=json.loads(result["response"])
            validation_expense=ExtractedExpense.model_validate(expense)

            if original_amount != validation_expense.amount:
                print("Amount mismatch!")
                continue

            print("validation successful!")
            print(validation_expense)

            return validation_expense

        except (json.JSONDecodeError, ValidationError, requests.exceptions.RequestException) as e:
                print("validation failed!")
                print(e)

    else:
        print("AI ectraction failed after 3 attemps.")
        print("Please enter your expense manually.")

if __name__=="__main__":
    user_input=input("Enter your expense:")
    result=extract_expense(user_input)
    print(result)
                 