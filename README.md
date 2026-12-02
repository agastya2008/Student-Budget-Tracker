# Student Budget Tracker

A Python-based application designed to help students manage their personal finances by recording income, tracking daily expenses, setting monthly budgets, and analysing spending habits.

## Features

- **Add Income:** Record income with its source and date.
- **Add Expenses:** Record expenses with categories and descriptions.
- **Budget Management:** Set and update monthly spending limits.
- **Transaction History:** View recorded income and expenses in a formatted table.
- **Expense Analysis:** Calculate total income, expenses, remaining balance, and category-wise spending.
- **Budget Status:** Check whether monthly expenses are within the set budget.

## Technologies Used

- Python
- CSV File Handling
- PrettyTable
- Datetime Module

## Expense Categories

1. Food
2. Transport
3. Education
4. Entertainment
5. Shopping
6. Other

## Project Structure

```text
Student-Budget-Tracker/
│
├── python budget_tracker.py
├── transactions.csv
├── budget.csv
└── README.md
```

*Note: CSV files are created by the program if they do not already exist. The filenames above are illustrative.*

## How to Run

1. Install Python on your system.
2. Install PrettyTable:

```bash
pip install prettytable
```

3. Open the project folder in VS Code.
4. Run the Python program:

```bash
python main.py
```

## Learning Outcomes

- Understanding Python functions and modular programming.
- Working with CSV files for data storage.
- Using loops, conditional statements and dictionaries.
- Handling invalid inputs using exception handling.
- Performing calculations and analysing financial data.

## Future Improvements

- Graphical expense dashboard.
- Multi-user login system.
- Automated budget alerts.
- PDF expense reports.

---

**Course:** Computational Thinking and Programming  
**Course Code:** 2026CSAE100  
**Academic Year:** 2026–27  
**University:** Bennett University