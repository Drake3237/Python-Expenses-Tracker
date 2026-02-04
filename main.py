import json


DATA_FILE = "expenses.json"

# Load expenses from the JSON file
def load_expenses() -> list:
    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []
    
    
# Save expenses to the JSON file
def save_expenses(expenses: list) -> None:
    with open(DATA_FILE, "w") as file:
        json.dump(expenses, file, indent=4)


# add a new expense with name, amount, and category
def add_expense():
    name = input("Enter expense name: ")
    category = input("Enter expense category: ")

    while True:
        try:
            amount = float(input("Enter expense amount: "))
            if amount < 0:
                print("Amount cannot be negative. Please enter a valid amount.")
                continue
            break
        except ValueError:
            print("Invalid amount. Please enter a number.")

    expense = {
        "name": name,
        "amount": amount,
        "category": category
    }

    expenses = load_expenses()
    expenses.append(expense)
    save_expenses(expenses)
    print("Expense added successfully.")


# View all expenses, each with its name, amount, and category
def view_expenses():
    expenses = load_expenses()
    if not expenses:
        print("No expenses recorded.")
        return

    for idx, expense in enumerate(expenses, start=1):
        print(f"{idx}. {expense['name']} - ${expense['amount']} ({expense['category']})")


# View total expenses
def view_total_expenses():
    expenses = load_expenses()
    total = 0
    for expense in expenses:
        total += expense['amount']
    print(f"Total Expenses: ${total}")


# View expenses grouped by category
def view_expenses_by_category():
    expenses = load_expenses()
    catategory_totals = {}

    for expense in expenses:
        category = expense['category']
        amount = expense['amount']
        if category in catategory_totals:
            catategory_totals[category] += amount
        else:
            catategory_totals[category] = amount

    print("Expenses by Category:")
    for category, total in catategory_totals.items():
        print(f"{category}: ${total:.2f}")


#delete an expense by its index1
def delete_expense():
    expenses = load_expenses()
    if not expenses:
        print("No expenses to delete.")
        return

    view_expenses()
    while True:
        try:
            idx = int(input("Enter the number of the expense to delete: "))
            if 1 <= idx <= len(expenses):
                break
            else:
                print("Invalid number. Please try again.")
        except ValueError:
            print("Invalid input. Please enter a number.")

    deleted_expense = expenses.pop(idx - 1)
    save_expenses(expenses)
    print(f"Deleted expense: {deleted_expense['name']} - ${deleted_expense['amount']} ({deleted_expense['category']})")


def main():
    while True:
        print("\nExpense Tracker")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. View Total Expenses")
        print("4. View Expenses by Category")
        print("5. Delete Expense")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            view_total_expenses()
        elif choice == "4":
            view_expenses_by_category()
        elif choice == "5":
            delete_expense()
        elif choice == "6":
            print("Exiting the Expense Tracker Successfully.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
