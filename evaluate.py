import json
from ollama_test import extract_expense

with open("evaluation_data.json", "r", encoding="utf-8") as file:
    expenses = json.load(file)

correct_items = 0
correct_amounts = 0
correct_categories = 0
fully_correct = 0
total = len(expenses)

for expense in expenses:

    print("\nSentence:", expense["sentence"])

    result = extract_expense(expense["sentence"])

    if result is None:
        print("Extraction failed!")
        continue

    item_correct = (
        expense["item"].strip().lower()
        == result.item.strip().lower()
    )

    amount_correct = (
        expense["amount"] == result.amount
    )

    category_correct = (
        expense["category"].strip().lower()
        == result.category.strip().lower()
    )

    if item_correct:
        correct_items += 1

    if amount_correct:
        correct_amounts += 1

    if category_correct:
        correct_categories += 1

    if item_correct and amount_correct and category_correct:
        fully_correct += 1

    print("Expected:", expense)
    print("Extracted:", result)

    print("Item correct:", item_correct)
    print("Amount correct:", amount_correct)
    print("Category correct:", category_correct)

    print("-----------------------")

if total > 0:
    print("\nEVALUATION RESULTS")
    print("Total examples:", total)

    print("Item accuracy:", correct_items / total * 100, "%")
    print("Amount accuracy:", correct_amounts / total * 100, "%")
    print("Category accuracy:", correct_categories / total * 100, "%")
    print("Overall accuracy:", fully_correct / total * 100, "%")

else:
    print("No examples to evaluate")