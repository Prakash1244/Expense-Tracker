from app.database.database import ExpenseTracker_Collection
import uuid

# Accept an expense dictionary.
# Insert it into MongoDB.
# Return a success message containing the inserted document ID.
# Handle an insertion error appropriately.

expense = {
        'id': str(uuid.uuid1()),
        'name': 'Coffee',
        'expense_date': '11/11/1111',
        'amount': 50,
        'category': 'Food'
    }

async def insert_one_expense(expense):
    try:
        result = await ExpenseTracker_Collection.insert_one(expense)

        return result.inserted_id

    except Exception as e:
        return f'Error: {e}'

# Accepts an expense ID.
# Searches MongoDB using that ID.
# Returns the matching expense.
# Handles the case where no expense is found.

async def get_expense(id):

    try:
        result = await ExpenseTracker_Collection.find_one({'id': id})

        if result is not None:
            return result
        else:
            return None

    except Exception as e:
        return f'Error: {e}'

async def get_all_expenses():
    try:
        expenses = []
        results = ExpenseTracker_Collection.find()

        async for result in results:
            expenses.append(result)

        if len(expenses) != 0:
            return expenses
        else:
            return 'Empty list'

    except Exception as e:
        return f'Error: {e}'

# Accept an expense ID and a new amount.
# Find the matching expense using its ID.
# Update its amount.
# Handle the case where no matching expense exists.
# Report whether the update succeeded.

async def update_expense(id, amount):
    try:
        result = await ExpenseTracker_Collection.update_one(
            {'id': id},
            {'$set': {'amount': amount}}
            )

        return result.matched_count

    except Exception as e:
        return f'Error: {e}'

# Accept an expense ID.
# Delete the matching document.
# Check deleted_count.
# Report whether deletion succeeded or the expense wasn't found.
# Handle database errors.

async def delete_expense(id):
    try:
        result = await ExpenseTracker_Collection.delete_one({'id': id})

        return result.deleted_count

    except Exception as e:
        return f'Error: {e}'
