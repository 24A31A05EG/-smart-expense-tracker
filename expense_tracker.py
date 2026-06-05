import csv
import os
from datetime import date

# ---- CONFIG ----
FILE_NAME = "expenses.csv"

# ---- SETUP ----
def setup_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Date", "Category", "Description", "Amount"])
        print("expenses.csv created!")

# ---- ADD EXPENSE ----
def add_expense():
    category_list = ["Food", "Travel", "Study", "Entertainment", "Other"]
    
    print("\nCategories:")
    for i, cat in enumerate(category_list, 1):
        print(f"  {i}. {cat}")
    
    choice = int(input("Choose a category (1-5): ")) - 1
    category = category_list[choice]
    
    description = input("Description (e.g. Lunch, Bus fare): ")
    amount = float(input("Amount (Rs.): "))
    today = str(date.today())
    
    with open(FILE_NAME, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([today, category, description, amount])
    
    print(f"Added: {category} - Rs.{amount}")

# ---- VIEW ALL ----
def view_expenses():
    print("\nAll Expenses:")
    print("-" * 50)
    total = 0
    with open(FILE_NAME, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            print(f"  {row['Date']} | {row['Category']:<15} | {row['Description']:<15} | Rs.{row['Amount']}")
            total += float(row['Amount'])
    print("-" * 50)
    print(f"  Total Spent: Rs.{total:.2f}")

# ---- MONTHLY SUMMARY ----
def monthly_summary():
    month = input("\nEnter month (YYYY-MM, e.g. 2025-06): ")
    category_totals = {}
    total = 0

    with open(FILE_NAME, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row['Date'].startswith(month):
                cat = row['Category']
                amt = float(row['Amount'])
                category_totals[cat] = category_totals.get(cat, 0) + amt
                total += amt

    print(f"\nSummary for {month}:")
    print("-" * 30)
    for cat, amt in category_totals.items():
        print(f"  {cat:<15}: Rs.{amt:.2f}")
    print("-" * 30)
    print(f"  Total Spent: Rs.{total:.2f}")

    budget = float(input("\nEnter your monthly budget (Rs.): "))
    savings = budget - total
    if savings >= 0:
        print(f"  Savings this month: Rs.{savings:.2f}")
    else:
        print(f"  Over budget by: Rs.{abs(savings):.2f}")

# ---- MAIN MENU ----
def main():
    setup_file()
    while True:
        print("\n====== Expense Tracker ======")
        print("  1. Add Expense")
        print("  2. View All Expenses")
        print("  3. Monthly Summary + Savings")
        print("  4. Exit")
        
        choice = input("\nEnter your choice: ")
        
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            monthly_summary()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()