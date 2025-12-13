import json
import os
from datetime import datetime
import argparse
import re
import calendar

expenses_file = 'expenses.json'
budget_file = 'budget.json'

def commit(committed_expenses):
    with open(expenses_file, "w") as file:
        json.dump(committed_expenses, file, indent=4)
        
def commit_budget(committed_budget):
    with open(budget_file, "w") as file:
        json.dump(committed_budget, file, indent=4)

def get_all_expenses():
    try:
        # If file exists but empty → return {}
        if os.path.getsize(expenses_file) == 0:
            return {}
        with open(expenses_file, "r") as file:
            all_expenses = json.load(file)
    except FileNotFoundError:
        all_expenses = {}
    return all_expenses

def get_monthly_budget():
    try:
        # If file exists but empty → return {}
        if os.path.getsize(budget_file) == 0:
            return {}
        with open(budget_file, "r") as file:
            all_budgets = json.load(file)
    except FileNotFoundError:
        all_budgets = {}
    return all_budgets

def get_month_name(month_number):
    month_name = calendar.month_name[month_number]
    return month_name

# function to parse date string
def valid_date(date_string):
    try:
        #converts a string into a datetime object using "%Y-%m-%d" format:
        return datetime.strptime(date_string, "%Y-%m-%d")
    except ValueError:
        raise argparse.ArgumentTypeError(f"Not a valid date: '{date_string}'. "
                                         f"Expected format: YYYY-MM-DD")


def extract_number(st):
    match = re.search(r'\d+(\.\d+)?', st)
    return float(match.group()) if match else None

def extract_month(date_str):
    d = datetime.strptime(date_str, "%Y-%m-%d")
    return d.month, d.strftime("%B") # month_number, month_name

