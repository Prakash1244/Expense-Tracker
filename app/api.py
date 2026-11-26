from fastapi import FastAPI, status, HTTPException
from pydantic import BaseModel
import uuid
from app.operations.operation import(
    insert_one_expense,
    get_all_expenses,
    update_expense,
    delete_expense
)
from fastapi.middleware.cors import CORSMiddleware

class ValidateExpense(BaseModel):
    name: str 
    expense_date: str
    amount: float 
    category: str 

class UpdateExpense(BaseModel):
    amount: float

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.post('/expenses/', status_code=status.HTTP_200_OK)
async def send_expense(data: ValidateExpense):
    expense_data = data.model_dump()

    expense_data['id'] = str(uuid.uuid1())

    result = await insert_one_expense(expense_data)
    return {
        'message': 'Expense added',
        'inserted_id': str(result),
        "expense_id": expense_data['id']
    }

@app.get('/expenses/', status_code=status.HTTP_200_OK)
async def retrieve_all_expenses():
    receives = await get_all_expenses()
    m = []

    if len(receives) == 0:
        return {
            'message': 'No expense Found'
        }
    
    for receive in receives:
        receive['_id'] = str(receive['_id'])
        m.append(receive)

    return m

# Receive the expense ID from the URL.
# Receive the new amount from the request body.
# Validate the amount.
# Call your existing update_expense() MongoDB function.
# Return an appropriate response.

@app.put('/expense/{expense_id}/', status_code=status.HTTP_200_OK)
async def update_by_expense_id(expense_id: str, amount: UpdateExpense):
    receive = await update_expense(expense_id, amount.amount)

    if receive == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND
        )
    return {'message': 'Successfully, updated'}

@app.delete('/expense/{expense_id}/', status_code=status.HTTP_200_OK)
async def delete_by_expense_id(expense_id: str):
    receive = await delete_expense(expense_id)

    return {"message":"Deleted Successfully"}