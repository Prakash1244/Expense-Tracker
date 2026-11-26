import pytest
from app.main import (
    add_expense,
    view_expenses,
    filter_expenses,
    calculate_total,
    find_highest_expense,
    delete_expense
)
from app.operations.operation import get_all_expenses

# Adds three expenses using await add_expense(...).
# Retrieves all expenses using await get_all_expenses().
# Verifies that three expenses were retrieved.

@pytest.mark.asyncio(loop_scope='session')
async def test_expense_tracker():
    await add_expense('movie', '11/25/2026', 460, 'Entertainment')
    await add_expense('cricket', '11/25/2026', 65, 'Sports')
    await add_expense('car', '11/25/2026', 250000, 'Vehicle')

    result = await get_all_expenses()

    assert len(result) == 6

    filtered = await filter_expenses('entertainment')

    assert len(filtered) == 1

    assert filtered[0]['name'] == 'movie' 

    total_expense = await calculate_total()

    assert total_expense == 250725.0

    highest_expense = await find_highest_expense()

    assert highest_expense['name'] == 'car'
    assert highest_expense['amount'] == 250000.0
    car_id = highest_expense['id']

    remove_expense = await delete_expense(car_id)

    assert remove_expense == 'Successfully deleted!!'

    retrieve_expense = await get_all_expenses()

    assert len(retrieve_expense) == 5
    