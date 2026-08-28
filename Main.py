expenses = []



total_expenses = 0

while True:

    print("===== PERSONAL FINANCE TRACKER =====")

    print("1. Add expense")
    print("2. Show balance")
    print("3. Quit")
    choice = int(input("Choose:"))

    if choice == "1":
        income = float(input("Income:"))
        expense = float(input("Expense cost:"))

    elif choice == "2":
        print("")
        print("Current Balance:", income - total_expenses)

    elif choice == "3":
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