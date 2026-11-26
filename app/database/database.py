import os
from dotenv import load_dotenv
from pymongo import AsyncMongoClient

load_dotenv()

MongoDB_URI = os.getenv('MONGODB_URI')

client = AsyncMongoClient(MongoDB_URI)

DB = client['ExpenseTrackerDB']

ExpenseTracker_Collection = DB['Expenses']

async def check_connection():
    try:
        await client.admin.command('ping')
        return 'Connected Successfully'

    except Exception as e:
        raise Exception (
            "The following error occurred: ", e
        )
