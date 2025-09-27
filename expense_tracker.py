import csv
import os
from datetime import datetime
expenses = []
budget_limits = {}

if os.path.exists("expenses.csv"):
    with open("expenses.csv", "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["amount"] = float(row["amount"])
            expenses.append(row)

def add_expense():
    print("\n--- Add Expense ---")
    amount_input = input("Enter amount: ")
    try:
        amount = float(amount_input)
    except ValueError:
        print("❌ Invalid amount.")
        return

    category = input("Enter category (e.g., Food, Rent): ").strip()

    date_input = input("Enter date (YYYY-MM-DD) or leave blank for today: ").strip()
    if date_input == "":
        date_str = datetime.today().strftime('%Y-%m-%d')
    else:
        try:
            datetime.strptime(date_input, '%Y-%m-%d')
            date_str = date_input
        except ValueError:
            print("❌ Invalid date format. Using today’s date.")
            date_str = datetime.today().strftime('%Y-%m-%d')

    expense = {
        "date": date_str,
        "amount": amount,
        "category": category
    }
    expenses.append(expense)
    print("✅ Expense added.")

def show_totals():
    if not expenses:
        print("ℹ️ No expenses to show.")
        return

    total = sum(exp["amount"] for exp in expenses)
    print(f"\n💰 Total spent: ${total:.2f}")

    category_totals = {}
    for exp in expenses:
        cat = exp["category"]
        category_totals[cat] = category_totals.get(cat, 0) + exp["amount"]

    print("\n📊 Spending by category:")
    for cat, amt in category_totals.items():
        print(f"- {cat}: ${amt:.2f}", end="")

        if cat in budget_limits and amt > budget_limits[cat]:
            print(" ⚠️ OVER BUDGET!")
        else:
            print()

def save_expenses():
    with open("expenses.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["date", "amount", "category"])
        writer.writeheader()
        writer.writerows(expenses)
    print("📁 Expenses saved to 'expenses.csv'")


def show_monthly_report():
    month = input("Enter month to filter by (YYYY-MM): ").strip()
    filtered = [exp for exp in expenses if exp["date"].startswith(month)]

    if not filtered:
        print(f"ℹ️ No expenses found for {month}.")
        return

    total = sum(exp["amount"] for exp in filtered)
    print(f"\n📅 Total spent in {month}: ${total:.2f}")

    category_totals = {}
    for exp in filtered:
        cat = exp["category"]
        category_totals[cat] = category_totals.get(cat, 0) + exp["amount"]

    print("\n📊 Spending by category in", month)
    for cat, amt in category_totals.items():
        print(f"- {cat}: ${amt:.2f}", end="")

        if cat in budget_limits and amt > budget_limits[cat]:
            print(" ⚠️ OVER BUDGET!")
        else:
            print()

def set_budget():
    print("\n--- Set Budget Limits ---")
    while True:
        category = input("Enter category name (or 'q' to quit): ").strip()
        if category.lower() == 'q':
            break

        limit_input = input(f"Enter monthly budget limit for '{category}': ")
        try:
            limit = float(limit_input)
            budget_limits[category] = limit
            print(f"✅ Set ${limit:.2f} limit for {category}")
        except ValueError:
            print("❌ Invalid number. Try again.")
            
def run_menu():
    while True:
        print("\n===== Expense Tracker Menu =====")
        print("1. Add Expense")
        print("2. Show Totals")
        print("3. Show Monthly Report")
        print("4. Set Budget Limits")
        print("5. Save & Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == '1':
            add_expense()
        elif choice == '2':
            show_totals()
        elif choice == '3':
            show_monthly_report()
        elif choice == '4':
            set_budget()
        elif choice == '5':
            save_expenses()
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please try again.")
            
if __name__ == "__main__":
    run_menu()
