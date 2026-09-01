expenses = []
total_expenses = 0
category_budgets = {}

income = float(input("Income: "))

def add_expense():

    category = input("Expense category:")
    expense = float(input("Expense cost:"))

    expense_data = {
    "category": category,
    "expense": expense
    }

    expenses.append(expense_data)

    return expense

def show_balance(income, total_expenses):

    remaining = income - total_expenses

    print("")
    print("Current Balance:", remaining)

def show_expenses():

    for expense_data in expenses:
        print(expense_data["category"])
        print(expense_data["expense"])

def category_summary():

    category_totals = {}

    for expense_data in expenses:

        if expense_data["category"] in category_totals:
            category_totals[expense_data["category"]] = category_totals[expense_data["category"]] + expense_data["expense"]
        else:
            category_totals[expense_data["category"]] = expense_data["expense"]

    print("===== CATEGORY SUMMARY =====")

    for category in category_totals:

        if category in category_budgets:
            remaining = category_budgets[category] - category_totals[category]
    
            print(f"{category}: £{category_totals[category]:.2f}")
    
            if remaining < 0:
                over_budget = abs(remaining)
                print(f"OVER BUDGET BY: £{over_budget:.2f}")
            else:
                print(f"Remaining: £{remaining:.2f}")

        else:
            print(f"{category}: £{category_totals[category]:.2f} | No budget set")

def set_budget():

    category = input("Expense category:")
    budget = float(input("Current budget:"))

    category_budgets[category] = budget

def show_budgets():

    for category in category_budgets:
        print(f"{category}: £{category_budgets[category]:.2f}")

while True:

    print("===== PERSONAL FINANCE TRACKER =====")
    print("1. Add expense")
    print("2. Show balance")
    print("3. Show expenses")
    print("4. Category summary")
    print("5. Set budget")
    print("6. Show budgets")
    print("7. Quit")

    choice = int(input("Choose: "))

    if choice == 1:
        expense = add_expense()
        total_expenses = total_expenses + expense

    elif choice == 2:
        show_balance(income, total_expenses)

    elif choice == 3:
        show_expenses()

    elif choice == 4:
        category_summary()

    elif choice == 5:
        set_budget()

    elif choice == 6:
        show_budgets()

    elif choice == 7:
        break