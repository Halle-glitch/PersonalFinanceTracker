income = float(input("Income:"))
category = input("Expense category:")
expense = float(input("Expense cost:"))

remaining = income - expense

expense_data = {
    "category": category,
    "expense": expense
}

print("Remaining:", remaining)
print(expense_data)