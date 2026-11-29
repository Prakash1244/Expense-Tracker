## Expense Tracker

Expense Tracker is a Python-based backend application that helps users manage and track their expenses.

The application allows users to:
- Add new expenses.
- View all recorded expenses.
- Filter expenses by category.
- Calculate total expenses.
- Find the highest expense.
- Update existing expenses.
- Delete expenses.

Each expense record contains the following information:
- **ID:** A unique identifier used to identify and manage individual expenses.
- **Name:** Name or description of the expense.
- **Expense Date:** Date on which the expense occurred.
- **Amount:** Monetary value of the expense.
- **Category:** Category to which the expense belongs.
	
## Features

### Original CLI Version
- **Add Expense:** Add expenses with name, date, amount, and category.
- **View Expenses:** Display all recorded expenses.
- **Filter by Category:** Filter expenses based on their category.
- **Calculate Total Expenses:** Calculate the total amount of recorded expenses.
- **Find Highest Expense:** Identify the expense with the highest amount.
- **Update Expense:** Modify an existing expense.
- **Delete Expense:** Remove an expense using its unique ID.

### Current FastAPI + MongoDB Version
- **Add Expense:** Create new expense records through a REST API.
- **View Expenses:** Retrieve all stored expense records.
- **Update Expense:** Update an existing expense using its unique ID.
- **Delete Expense:** Delete an expense using its unique ID.
- **Data Validation:** Validate incoming expense data using Pydantic.
- **Asynchronous Database Operations:** Interact with MongoDB using PyMongo's `AsyncMongoClient`.

## Technologies Used

- **Python** – Core programming language.
- **FastAPI** – Building REST APIs.
- **MongoDB** – Storing expense records.
- **PyMongo (AsyncMongoClient)** – Asynchronous MongoDB operations.
- **Pydantic** – Request data validation.
- **Pytest** – Automated testing.
- **HTTPX** – Testing API endpoints.
- **python-dotenv** – Loading environment variables from `.env`.
- **Git & GitHub** – Version control and source code management.

## Project Structure

```text
Expense-Tracker/
│
├── app/
│   ├── __init__.py
│   ├── api.py
│   ├── main.py
│   ├── database/
│   │   ├── __init__.py
│   │   └── database.py
│   └── operations/
│       ├── __init__.py
│       └── operation.py
│
├── frontend/
│   ├── index.html
│   ├── script.js
│   └── style.css
│
├── tests/
│   ├── __init__.py
│   ├── test_connection.py
│   ├── test_operation.py
│   ├── test_main.py
│   ├── test_main_mongodb.py
│   └── legacy_main_test_notes.py
│
├── .gitignore
├── requirement.txt
└── README.md
```

### Application Architecture

The backend follows a modular structure that separates API handling, application operations, and database access.

- **API Layer (`api.py`):** Handles incoming HTTP requests and API responses.
- **Application Layer (`operation.py`):** Manages expense-related operations.
- **Database Layer (`database.py`):** Manages MongoDB connectivity and database interactions.

**Request flow:**

`Client → api.py → operation.py → database.py → MongoDB`

The `frontend/` directory contains a ready-made interface for interacting with the backend API.

## API Endpoints

The application exposes the following REST API endpoints:

| HTTP Method | Endpoint | Description |
|---|---|---|
| POST | `/expenses/` | Add a new expense |
| GET | `/expenses/` | Retrieve all expenses |
| PUT | `/expense/{expense_id}/` | Update an existing expense using its unique ID |
| DELETE | `/expense/{expense_id}/` | Delete an expense using its unique ID |

### API Features

- Create, retrieve, update, and delete expense records.
- Validate incoming request data using Pydantic.
- Identify individual expenses using unique UUIDs.
- Store and retrieve expense records from MongoDB.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Prakash1244/Expense-Tracker.git
cd Expense-Tracker
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate the virtual environment:

**Windows:**
```bash
.venv\Scripts\activate
```

**Linux / macOS:**
```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirement.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root directory and add your MongoDB connection string:

```env
MONGODB_URI=your_mongodb_connection_string
```

Replace the placeholder with your actual MongoDB connection string.

### 5. Start the application

```bash
uvicorn app.api:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```
## Running Tests

The project uses Pytest for automated testing and HTTPX for API endpoint testing.

Run the following command from the project root directory:

```bash
pytest
```

The test suite covers:

- Original CLI application functionality.
- MongoDB connection.
- Database operations.
- FastAPI endpoint functionality.

## Project Highlights

- Implemented RESTful CRUD operations using FastAPI.
- Integrated MongoDB with asynchronous database operations using PyMongo's `AsyncMongoClient`.
- Used Pydantic for request data validation.
- Organized the backend into separate API, application, and database layers.
- Used UUIDs to uniquely identify expense records.
- Configured database connectivity through environment variables.
- Implemented automated tests using Pytest and HTTPX.
