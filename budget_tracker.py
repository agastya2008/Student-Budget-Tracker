import csv
from datetime import datetime
from prettytable import PrettyTable


TRANSACTION_FILE = "transactions.csv"
BUDGET_FILE = "budget.csv"


# -----------------------------------------
# Create CSV files automatically
# -----------------------------------------

def create_files():

    try:
        with open(TRANSACTION_FILE, "r"):
            pass

    except FileNotFoundError:

        with open(TRANSACTION_FILE, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                "Date",
                "Type",
                "Category",
                "Description",
                "Amount"
            ])


    try:
        with open(BUDGET_FILE, "r"):
            pass

    except FileNotFoundError:

        with open(BUDGET_FILE, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow(["Budget"])
            writer.writerow([0])


# -----------------------------------------
# Add Income
# -----------------------------------------

def add_income():

    print("\n----- ADD INCOME -----")

    try:

        amount = float(input("Enter income amount: ₹"))

        if amount <= 0:
            print("Amount must be greater than 0.")
            return

    except ValueError:

        print("Please enter a valid number.")
        return

    source = input("Enter income source: ")

    date = datetime.now().strftime("%Y-%m-%d")

    with open(TRANSACTION_FILE, "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            date,
            "Income",
            "Income",
            source,
            amount
        ])

    print("Income added successfully.")


# -----------------------------------------
# Add Expense
# -----------------------------------------

def add_expense():

    print("\n----- ADD EXPENSE -----")

    try:

        amount = float(input("Enter expense amount: ₹"))

        if amount <= 0:
            print("Amount must be greater than 0.")
            return

    except ValueError:

        print("Please enter a valid number.")
        return

    print("\nCategories:")
    print("1. Food")
    print("2. Transport")
    print("3. Education")
    print("4. Entertainment")
    print("5. Shopping")
    print("6. Other")

    choice = input("Choose category: ")

    categories = {
        "1": "Food",
        "2": "Transport",
        "3": "Education",
        "4": "Entertainment",
        "5": "Shopping",
        "6": "Other"
    }

    if choice not in categories:
        print("Invalid category.")
        return

    category = categories[choice]

    description = input("Enter description: ")

    date = datetime.now().strftime("%Y-%m-%d")

    with open(TRANSACTION_FILE, "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            date,
            "Expense",
            category,
            description,
            amount
        ])

    print("Expense added successfully.")


# -----------------------------------------
# Set Budget
# -----------------------------------------

def set_budget():

    print("\n----- SET MONTHLY BUDGET -----")

    try:

        budget = float(input("Enter monthly budget: ₹"))

        if budget <= 0:
            print("Budget must be greater than 0.")
            return

    except ValueError:

        print("Please enter a valid number.")
        return

    with open(BUDGET_FILE, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(["Budget"])
        writer.writerow([budget])

    print("Monthly budget set successfully.")


# -----------------------------------------
# Get Budget
# -----------------------------------------

def get_budget():

    with open(BUDGET_FILE, "r") as file:

        reader = csv.reader(file)

        next(reader)

        row = next(reader)

        return float(row[0])


# -----------------------------------------
# View Transactions
# -----------------------------------------

def view_transactions():

    print("\n----- TRANSACTION HISTORY -----")

    table = PrettyTable()

    table.field_names = [
        "Date",
        "Type",
        "Category",
        "Description",
        "Amount"
    ]

    with open(TRANSACTION_FILE, "r") as file:

        reader = csv.DictReader(file)

        found = False

        for row in reader:

            found = True

            table.add_row([
                row["Date"],
                row["Type"],
                row["Category"],
                row["Description"],
                "₹" + row["Amount"]
            ])

    if found:
        print(table)

    else:
        print("No transactions found.")


# -----------------------------------------
# Analyze Current Month Expenses
# -----------------------------------------

def analyze_expenses():

    current_month = datetime.now().strftime("%Y-%m")

    print(f"\n========== EXPENSE ANALYSIS: {current_month} ==========")

    total_income = 0
    total_expense = 0

    category_expenses = {}

    with open(TRANSACTION_FILE, "r") as file:

        reader = csv.DictReader(file)

        for row in reader:

            # Ignore transactions from other months.
            if not row["Date"].startswith(current_month):
                continue

            amount = float(row["Amount"])

            if row["Type"] == "Income":
                total_income += amount

            elif row["Type"] == "Expense":

                total_expense += amount

                category = row["Category"]

                if category not in category_expenses:
                    category_expenses[category] = 0

                category_expenses[category] += amount


    balance = total_income - total_expense

    print(f"Total Income   : ₹{total_income:.2f}")
    print(f"Total Expenses : ₹{total_expense:.2f}")
    print(f"Balance        : ₹{balance:.2f}")


    # -----------------------------------------
    # Category Analysis
    # -----------------------------------------

    if total_expense > 0:

        print("\n----- CATEGORY ANALYSIS -----")

        table = PrettyTable()

        table.field_names = [
            "Category",
            "Amount",
            "Percentage"
        ]

        for category in category_expenses:

            amount = category_expenses[category]

            percentage = (amount / total_expense) * 100

            table.add_row([
                category,
                f"₹{amount:.2f}",
                f"{percentage:.2f}%"
            ])

        print(table)


        # Highest spending category

        highest_category = max(
            category_expenses,
            key=category_expenses.get
        )

        highest_amount = category_expenses[highest_category]

        print(
            f"\nHighest Spending Category: "
            f"{highest_category} "
            f"(₹{highest_amount:.2f})"
        )

    else:
        print("\nNo expenses recorded for this month.")


    # -----------------------------------------
    # Budget Analysis for Current Month
    # -----------------------------------------

    budget = get_budget()

    if budget > 0:

        remaining = budget - total_expense

        percentage_used = (total_expense / budget) * 100

        print("\n----- BUDGET ANALYSIS -----")

        print(f"Monthly Budget : ₹{budget:.2f}")
        print(f"Amount Spent   : ₹{total_expense:.2f}")
        print(f"Remaining      : ₹{remaining:.2f}")
        print(f"Budget Used    : {percentage_used:.2f}%")

        if remaining < 0:
            print("Status: Budget exceeded.")

        else:
            print("Status: Within budget.")

    else:
        print("\nNo monthly budget has been set.")


# -----------------------------------------
# Main Program
# -----------------------------------------

def main():

    create_files()

    while True:

        print("\n======================================")
        print("      STUDENT BUDGET TRACKER")
        print("======================================")

        print("1. Add Income")
        print("2. Add Expense")
        print("3. Set Monthly Budget")
        print("4. View Transactions")
        print("5. Analyze Expenses")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_income()

        elif choice == "2":
            add_expense()

        elif choice == "3":
            set_budget()

        elif choice == "4":
            view_transactions()

        elif choice == "5":
            analyze_expenses()

        elif choice == "6":
            print("\nThank you for using Student Budget Tracker.")
            break

        else:
            print("\nInvalid choice. Please try again.")


# Start program
main()
