import shlex
from argparse import ArgumentParser
from helper_functions import *

# prog sets the name of your program in help messages.
expense_parser = ArgumentParser(prog='expense-tracker')

# dest: the name of the variable where argparse will store the parsed value.
cmd_parser = expense_parser.add_subparsers(dest="command")

# add command
add_parser = cmd_parser.add_parser("add")
add_parser.add_argument("--amount", type=str, required=True)
add_parser.add_argument('--description', type=str, required=True)
add_parser.add_argument('--date', type=valid_date, help="Date of expense (YYYY-MM-DD)")
add_parser.add_argument('--category', type=str)

# add-budget command
add_budget_parser = cmd_parser.add_parser("add-budget")
add_budget_parser.add_argument('--month', type=int, required=True)
add_budget_parser.add_argument('--amount', type=str, required=True)

# update command
update_parser = cmd_parser.add_parser("update")
update_parser.add_argument('--id', type=int, required=True)
update_parser.add_argument("--amount", type=str)
update_parser.add_argument('--description', type=str)
update_parser.add_argument('--date', type=valid_date, help="Date of expense (YYYY-MM-DD)")
update_parser.add_argument('--category', type=str)

# delete command
delete_parser = cmd_parser.add_parser('delete')
delete_parser.add_argument('--id', type=int)

# list command
list_parser = cmd_parser.add_parser('list')

# summary command
summary_parser = cmd_parser.add_parser('summary')
summary_parser.add_argument('--month', type=int)
summary_parser.add_argument('--category', type=str)

while True:
    user_input = input("Enter your command: expense-tracker ")
    cmd_args = shlex.split(user_input)
    args = expense_parser.parse_args(cmd_args)

    if args.command == 'add':
        expenses = get_all_expenses()
        budgets = get_monthly_budget()
        last_expense_id = max(int(key) for key in expenses.keys()) if expenses else 0
        expense_id = last_expense_id + 1

        month_number = args.date.month
        month_name = calendar.month_name[month_number]
        month_budget = budgets.get(str(month_number), {}).get('budget', 0)
        if 0 < month_budget < month_budget + extract_number(args.amount):
            print(f"⚠ Warning: Total expenses for {month_name} exceed the budget!")

        expenses[expense_id] = {'description': args.description,
                                'amount': args.amount,
                                'date': args.date.strftime("%Y-%m-%d") if args.date else datetime.today().strftime("%Y-%m-%d"),
                                'category': args.category if args.category else ""}

        commit(expenses)
        print(f"Expense added successfully (ID: {expense_id})")

    if args.command == 'add-budget':
        budgets = get_monthly_budget()
        budgets[args.month] = {'budget': extract_number(args.amount)}
        commit_budget(budgets)
        print(f"Budget for {get_month_name(args.month)} added successfully")

    if args.command == 'update':
        if args.amount is None and args.description is None and args.date is None and args.category is None:
            print("Error: You must provide at least one of --amount, --description, --date or --category to update")
            continue

        expenses = get_all_expenses()
        expense_id = str(args.id)
        if expense_id not in expenses:
            print(f"No expense found with ID {expense_id}")
            continue

        if args.description is not None:
            expenses[expense_id]['description'] = args.description
        if args.amount is not None:
            expenses[expense_id]['amount'] = args.amount
        if args.date is not None:
            expenses[expense_id]['date'] = args.date.strftime("%Y-%m-%d")
        if args.category is not None:
            expenses[expense_id]['category'] = args.category

        commit(expenses)
        print(f"Expense updated successfully (ID: {expense_id})")

    if args.command == 'delete':
        expenses = get_all_expenses()
        expense_id = str(args.id)

        if expense_id not in expenses:
            print(f"No expense found with ID {expense_id}")
            continue

        del expenses[expense_id]
        commit(expenses)
        print(f"Expense deleted successfully (ID: {expense_id})")

    if args.command == 'list':
        expenses = get_all_expenses()
        if not expenses:
            print("No expenses found")
        else:
            print(f"{'ID':<4} {'Date':<12} {'Description':<20} {'Amount':<12} {'Category'}")

            for expense_id, data in expenses.items():
                date = data.get("date")
                description = data.get("description", "")
                amount = data.get("amount", 0)
                category = data.get("category", "")
                print(f"{expense_id:<4} {date:<12} {description:<20} {amount:<12} {category}")

    if args.command == "summary":
        expenses = get_all_expenses()
        total_amount = 0

        for data in expenses.values():
            # Filter by month
            if args.month:
                month_number, month_name = extract_month(data["date"])
                if month_number != int(args.month):
                    continue

            # Filter by category
            if args.category:
                if data.get("category") != args.category:
                    continue

            amount = extract_number(data["amount"])
            if amount is not None:
                total_amount += amount

        # Build message
        if args.month and args.category:
            print(
                f"Total expenses for {month_name} in category '{args.category}': {total_amount}"
            )
        elif args.month:
            print(f"Total expenses for {month_name}: {total_amount}")
        elif args.category:
            print(f"Total expenses for category '{args.category}': {total_amount}")
        else:
            print(f"Total expenses: {total_amount}")





