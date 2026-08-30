expenses = []
total_expenses = 0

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

while True:

    print("===== PERSONAL FINANCE TRACKER =====")
    print("1. Add expense")
    print("2. Show balance")
    print("3. Show expenses")
    print("4. Quit")

    choice = int(input("Choose: "))


    if choice == 1:
        
        expense = add_expense()
        total_expenses = total_expenses + expense

    elif choice == 2:

        show_balance(income, total_expenses)

    elif choice == 3:

        show_expenses()
        
    elif choice == 4:
        break