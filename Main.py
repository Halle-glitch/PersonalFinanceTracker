expenses = []

income = float(input("Income:"))

total_expenses = 0

while True:

    print("")
    print("Current Balance:", income - total_expenses)

    category = input("Expense category: (Q to quit)")

    if category == "Q":
        break

    expense = float(input("Expense cost:"))

    expense_data = {
        "category": category,
        "expense": expense
    }

    expenses.append(expense_data)

    total_expenses = total_expenses + expense

    remaining = income - total_expenses

    print("Expense:", expense)
    print("Remaining:", remaining)
    print("Expense data:", expense_data)
    print("All expenses:", expenses)