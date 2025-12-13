# Expense Tracker CLI

A command-line Expense Tracker built with Python. This project allows users to manage daily expenses, track monthly spending, set monthly budgets and receive warnings when budgets are exceeded.

This project is a solution for the Roadmap.sh assignment:
👉 [https://roadmap.sh/projects/expense-tracker](https://roadmap.sh/projects/expense-tracker)

---

## ✨ Features

* Add expenses with description, amount, category, and date
* Update or delete existing expenses
* List all expenses in a readable table format
* View expense summaries:

  * Total expenses
  * By month
  * By category
* Set a monthly budget
* Warn the user when expenses exceed the monthly budget
* Data persistence using JSON files

---

## 📁 Data Storage

The application uses two JSON files:

* `expenses.json` → stores all expenses
* `budgets.json` → stores monthly budgets

This separation keeps the data clean and easy to maintain.

---

## 🚀 Usage

The CLI command is called `expense-tracker`.

### Add an expense

```bash
expense-tracker add --description "Lunch" --amount 20$ --category food --date 2025-08-12
```

### Update an expense

```bash
expense-tracker update --id 1 --amount 25$
```

### Delete an expense

```bash
expense-tracker delete --id 1
```

### List all expenses

```bash
expense-tracker list
```

Example output:

```
ID  Date        Description   Category   Amount
1   2025-08-06  Lunch         food       $20
2   2025-08-06  Dinner        food       $10
```

---

### View summary

#### Total expenses

```bash
expense-tracker summary
```

#### Expenses for a specific month

```bash
expense-tracker summary --month 8
```

#### Expenses for a category

```bash
expense-tracker summary --category food
```

---

### Add a monthly budget

```bash
expense-tracker add-budget --month 8 --amount 500$
```

If expenses exceed the budget, the program prints a warning:

```
⚠ Warning: Total expenses for August exceed the budget (500)
```

---

## 📌 Notes

* Dates must follow the format: `YYYY-MM-DD`
* Amounts can include currency symbols (e.g. `20$`, `30€`, `10 NIS`)
* The application validates input and handles missing data gracefully


Feel free to fork, improve, or extend this project 🚀
