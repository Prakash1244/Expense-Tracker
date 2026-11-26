from app.operations.operation import *
import pytest_asyncio
import pytest
import uuid

@pytest_asyncio.fixture
async def expense():
    return {
        'id': str(uuid.uuid1()),
        'name': 'egg',
        'expense_date': '11/11/1111',
        'amount': 50,
        'category': 'food'
    }

@pytest.mark.asyncio(loop_scope="session")
async def test_insert_one_expense(expense):
    result = await insert_one_expense(expense)

    assert result is not None

@pytest.mark.asyncio(loop_scope="session")
async def test_get_expense(expense):
    await insert_one_expense(expense)

    result = await get_expense(expense['id'])

    assert result is not None

    assert result['name'] == expense['name']

@pytest.mark.asyncio(loop_scope="session")
async def test_get_all_expenses(expense):
    await insert_one_expense(expense)

    result = await get_all_expenses()

    assert result is not None

    assert isinstance(result, list)

    assert (item['name'] == expense['name'] for item in result)

@pytest.mark.asyncio(loop_scope="session")
async def test_update_expense(expense):
    await insert_one_expense(expense)

    await update_expense(expense['id'], 100)

    result = await get_expense(expense['id'])

    assert result is not None

    assert result['amount'] == 100

@pytest.mark.asyncio(loop_scope="session")
async def test_delete_expense(expense):

    await insert_one_expense(expense)

    result = await get_expense(expense['id'])

    assert result is not None

    await delete_expense(expense['id'])

    result = await get_expense(expense['id'])

    assert result is None
