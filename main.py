import json
import os

FILENAME = "expenses.json"

# Load expenses from file
def load_expenses():
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as f:
            return json.load(f)
    return []

# Save expenses to file
def save_expenses(expenses):
    with open(FILENAME, "w") as f:
        json.dump(expenses, f, indent=4)

# Add a new expense
def add_expense():
    title = input("Expense title: ")
    amount = float(input("Amount: "))
    expenses.append({"title": title, "amount": amount})
    save_expenses(expenses)
    print("Expense added!")

# View all expenses
def view_expenses():
    if not expenses:
        print("No expenses yet.")
        return
    for i, exp in enumerate(expenses):
        print(f"{i+1}. {exp['title']} - ${exp['amount']}")
    print(f"Total: ${sum(exp['amount'] for exp in expenses):.2f}")

# Delete expense
def delete_expense():
    view_expenses()
    index = int(input("Enter number to delete: ")) - 1
    if 0 <= index < len(expenses):
        removed = expenses.pop(index)
        save_expenses(expenses)
        print(f"Deleted {removed['title']}")
    else:
        print("Invalid choice")

# Main loop
expenses = load_expenses()
while True:
    print("\nExpense Tracker")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Delete Expense")
    print("4. Exit")
    choice = input("Choose option: ")
    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        delete_expense()
    elif choice == "4":
        break
    else:
        print("Invalid choice")