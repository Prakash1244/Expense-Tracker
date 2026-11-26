from app.operations.operation import (
  insert_one_expense,
  get_all_expenses,
  delete_expense as delete_expense_from_db
)    
from app.database.database import client
from datetime import datetime
import uuid
import asyncio

async def add_expense(name, expense_date, amount, category):
    

    if len(name.strip())==0 or name.replace(' ','').isalpha() == False:
      return "Name can't be other than character"

    if len(category.strip())==0:
      return "Category can't be other than character"

    try:
      amount=float(amount)
    except ValueError:
      return 'Amount must be numberic'

    if amount <= 0:
      return "amount must be greater than zero"

    try:
      datetime.strptime(expense_date, '%m/%d/%Y')

    except (ValueError, TypeError):
      return 'Invalid date!, Please enter in this format: mm/dd/YYYY'

    expense_id = uuid.uuid1()

    expense={
        'id': str(expense_id),
        'name': name,
        'expense_date': expense_date,
        'amount': amount,
        'category': category
    }
    result = await insert_one_expense(expense)

    return f'Expense added successfully. ID: {result}'

# expenses = [{'name': name, 'expense_date': expense_date, 'amount': amount, 'category': category}]

async def view_expenses():

  expenses = await get_all_expenses()

  if len(expenses) == 0:
    return 'No, expense are available!!'

  result = []

  for expense in expenses:
    expense_detail = (
        f'id: {expense['id']}\n'
        f'name: {expense['name']}\n'
        f'amount: {expense['amount']}\n'
        f'category: {expense['category']}\n'
        f'date: {expense['expense_date']}'
    )
    
    result.append(expense_detail)

  return '\n\n'.join(result) + '\n'

# Receive the expenses list and requested category.
# Create an empty list to hold matching expenses.
# Iterate through all expenses.
# Compare each expense's category with the requested category.
# If it matches, add that expense to the matching list.
# Check whether matching expenses exist.
# Return an appropriate message or the matching records.
# [
#     {"name": "Lunch", "date": "11/19/2026", "amount": 250, "category": "Food"},
#     {"name": "Dinner", "date": "11/19/2026", "amount": 300, "category": "Food"}
# ]

async def filter_expenses(category):

    expenses = await get_all_expenses()

    if len(expenses) == 0:
      return 'No expenses are available'

    expense_by_category = []

    for expense in expenses:
      if category.lower() in expense['category'].lower():
        expense_by_category.append(expense)

    if len(expense_by_category) ==0:
      return 'No matching expense found!!'
    
    return expense_by_category


# Receive the expenses list.
# Check whether the list is empty.
# If empty, return an appropriate message.
# Initialize a variable to store the total.
# Iterate through all expenses.
# Extract each expense's amount.
# Add each amount to the total.
# Return the calculated total.

async def calculate_total():

  expenses = await get_all_expenses()

  if len(expenses) == 0:
    return 'No expense found!!'

  total_expense = 0

  for expense in expenses:
    total_expense += expense['amount']

  return total_expense

# Receive the expenses list.
# Check whether the list is empty.
# Initialize a variable to track the highest expense.
# Iterate through all expenses.
# Compare each expense's amount with the current highest amount.
# If the new expense is higher, update the tracking variable.
# Return the highest expense.

async def find_highest_expense():

    expenses = await get_all_expenses()

    if len(expenses) == 0:
      return 'No expense found!!'

    highest_expense = expenses[0]

    for expense in expenses:
      if expense['amount'] > highest_expense['amount']:
        highest_expense = expense

    return highest_expense

# Receive the expense ID.
# Search for an expense with the matching ID.
# If no matching expense exists, return an error message.
# If a match exists, remove that expense from the list.
# Return a successful deletion message.

async def delete_expense(expense_id):

    result = await delete_expense_from_db(expense_id)

    if result == 1:
      return 'Successfully deleted!!'

    return 'Expense not Found!!'
    

# ========== EXPENSE TRACKER ==========

# 1. Add Expense
# 2. View All Expenses
# 3. Filter Expenses by Category
# 4. Calculate Total Expenditure
# 5. Find Highest Expense
# 6. Delete Expense
# 7. Exit

# Enter your choice:

async def main():
  try:
    while True:
      print(f'==========================Expense Tracking====================')

      print(f'1. Add Expense')
      print(f'2. View all Expenses')
      print(f'3. Filter Expense by Category')
      print(f'4. Calculate Total Expenditure')
      print(f'5. Find Higest Expense')
      print(f'6. Delete Expense')
      print(f'7. Exit')

      user_input = input('Enter your choice: ')

      if user_input == '1':
        name = input('Enter name of expense: ')
        date = input('Enter expense date in mm/dd/YYYY format: ')
        amount = input('Enter expense amount: ')
        category = input('Expense category: ')
        result = await add_expense(name, date, amount, category)
        print(result)

      elif user_input == '2':
        view = await view_expenses()
        if view is not None:
          print(view)

      elif user_input == '3':
        category = input('Filter by category: ')
        filtered_expense = await filter_expenses(category)
        print(filtered_expense)

      elif user_input == '4':
        total_expense = await calculate_total()
        print(f'Total Expenditure: {total_expense}')

      elif user_input == '5':
        highest_expense = await find_highest_expense()
        print(f'Highest Expense on: {highest_expense}')

      elif user_input == '6':
        id = input('Enter id want to delete: ')
        remove_expense = await delete_expense(id)
        print(remove_expense)

      elif user_input == '7':
        print('Exiting Expenses Tracker...')
        break

      else:
        print('Invalid Input')

  finally:
    await client.close()

if __name__ == "__main__":
    asyncio.run(main())