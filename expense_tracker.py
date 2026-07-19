from expense import Expense
import csv
import os
from datetime import datetime

import expense


class ExpenseTracker:

    def __init__(self):
        self.expenses = []
        self.filename = "expenses.csv"
        self.load_expenses()

    def load_expenses(self):
        if not os.path.exists(self.filename):
            return
        with open(self.filename, "r", newline="") as file:
            reader = csv.reader(file)
            next(reader, None)  
            for row in reader:
                if len(row) == 5:
                    self.expenses.append(
                        Expense(int(row[0]), row[1], float(row[2]), row[3], row[4])
                    )

    def save_expenses(self):
        with open(self.filename, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Title", "Amount", "Category", "Date"])  #Write header
            for e in self.expenses:
                writer.writerow([e.id, e.title, e.amount, e.category, e.date])

    def add_expense(self):
        title = input("Enter Expense Title: ")

        while True:
            try:
                amount = float(input("Enter Expense Amount: "))
                break
            except ValueError:
                print("Invalid amount!")

        category = input("Enter Category: ")
        date = input("Enter Date (DD-MM-YYYY) or press Enter: ")

        if date == "":
            date = datetime.now().strftime("%d-%m-%Y")

        expense_id = 101 if not self.expenses else self.expenses[-1].id + 1

        self.expenses.append(
            Expense(expense_id, title, amount, category, date)
        )
        print("Success: New record securely appended!")
        print(f"Generated ID: {expense_id}")

    def view_expenses(self):
        if not self.expenses:
            print("No Expenses Found!")
            return

        print("\nID\tTitle\tAmount\tCategory\tDate")
        print("-" * 60)

        for e in self.expenses:
            print(f"{e.id}\t{e.title}\t{e.amount}\t{e.category}\t{e.date}")

    def search_expense(self):
        expense_id = int(input("Enter Expense ID: "))

        for e in self.expenses:
            if e.id == expense_id:
                print("\nExpense Found")
                print("ID:", e.id)
                print("Title:", e.title)
                print("Amount:", e.amount)
                print("Category:", e.category)
                print("Date:", e.date)
                return

        print("Expense Not Found!")

    def update_expense(self):
        expense_id = int(input("Enter Expense ID: "))

        for e in self.expenses:
            if e.id == expense_id:
                e.title = input("Enter New Title: ")
                e.amount = float(input("Enter New Amount: "))
                e.category = input("Enter New Category: ")

                new_date = input("Enter New Date (Press Enter to keep old): ")
                if new_date:
                    e.date = new_date

                print("Expense Updated Successfully!")
                return

        print("Expense Not Found!")

    def delete_expense(self):
        expense_id = int(input("Enter Expense ID: "))

        for e in self.expenses:
            if e.id == expense_id:
                self.expenses.remove(e)
                print("Expense Deleted Successfully!")
                return

        print("Expense Not Found!")

    def summary(self):
        if not self.expenses:
            print("No Expenses Found!")
            return

        total = sum(e.amount for e in self.expenses)
        print("\n========== EXPENSE SUMMARY ==========")
        print("\n================= EXPENSE SUMMARY =================")
        print(f"Grand Total Expenditure : ₹{total:.2f}")
        print(f"Total Expenses : {len(self.expenses)}")

        category_totals = {}
        for e in self.expenses:
            category_totals[e.category] = category_totals.get(e.category, 0) + e.amount

        print("\nCategory Wise Summary:")
        for category, amount in category_totals.items():
            print(f"{category}: ₹{amount:.2f}")
            print("=" * 50)