import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from app.api import app
import uuid

@pytest.fixture
def expense():
    return {
        'id': str(uuid.uuid1()),
        'name': 'milk',
        'expense_date': '11/21/2026',
        'amount': 50,
        'category': 'food'
    }

@pytest_asyncio.fixture
async def client():
    transport = ASGITransport(app=app)

    async with AsyncClient(
        transport=transport,
        base_url='http://test'
        ) as client:
        yield client

@pytest.mark.asyncio(loop_scope='session')
async def test_send_expense(client, expense):
    response = await client.post('/expenses/', json=expense)

    print("Status:", response.status_code)
    print("Response:", response.text)

    data = response.json()

    assert response.status_code == 200
    assert data['message'] == 'Expense added'
    assert data['inserted_id'] is not None

@pytest.mark.asyncio(loop_scope='session')
async def test_get_expense(client, expense):
    insert = await client.post('/expenses/', json=expense)

    response = await client.get('/expenses/')

    data = response.json()

    assert response.status_code == 200
    assert data[0]['name'] == 'milk'
    assert isinstance(data, list)
    assert (item['id']==expense['id'] for item in data)

@pytest.mark.asyncio(loop_scope='session')
async def test_update_expense(client, expense):

    insert = await client.post('/expenses/', json=expense)

    insert_data = insert.json()
    expense_id = insert_data['expense_id']

    response = await client.put(f'/expense/{expense_id}/', json={'amount': 100})

    data = response.json()

    print(f'status: {response.status_code}')
    print(f'reponse: {response.text}')

    assert response.status_code == 200
    assert data['message'] == 'Successfully, updated'

    result = await client.get('/expenses/')

    expenses = result.json()

    updated_expense = None

    for item in expenses:
        if item['id'] == expense_id:
            updated_expense = item
            break

    print(f'status: {result.status_code}')
    print(f'reponse: {result.text}')
    assert updated_expense is not None
    assert updated_expense['amount'] == 100.0

@pytest.mark.asyncio(loop_scope='session')
async def test_delete_expense(client, expense):
    insert = await client.post('/expenses/', json=expense)

    inserted_id = insert.json()
    expense_id = inserted_id['expense_id']

    response = await client.delete(f'/expense/{expense_id}/')

    data = response.json()

    assert response.status_code == 200
    assert data['message'] == "Deleted Successfully"

    response_check = await client.get(f'/expenses/')

    data = response_check.json()

    check_expense = None

    for item in data:
        if item['id'] == expense_id:
            check_expense = item

    assert check_expense is None