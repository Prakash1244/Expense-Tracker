from app.main import (
    expenses,
    add_expense,
    view_expenses,
    calculate_total,
    filter_expenses,
    find_highest_expense,
    delete_expense
)

def test_expense_tracker():

    # add_expense
    add_expense('milk', '01/01/2000', '50', 'food')
    add_expense('bus ticket', '01/01/2000', '20', 'travel')
    add_expense('movie', '01/01/2000', '400', 'entertainment')

    # verify_all_expenses
    assert len(expenses) == 3

    # filter test
    filtered = filter_expenses(expenses, 'entertainment')

    assert len(filtered) == 1
    assert filtered[0]['name'] == 'movie'

    # calculate total
    assert calculate_total(expenses) == 470.0

    # find_highest_expense
    highest = find_highest_expense(expenses)
    assert highest['amount'] == 400.0
    assert highest['name'] == 'movie'

    # delete_expense
    milk_id = expenses[0]['id']
    delete_expense(expenses, milk_id)

    # verify_remaining_expenses
    assert len(expenses) == 2