# Employee Management REST API

A backend application built with Python and FastAPI to manage employee records through RESTful APIs.

## Project Overview

The Employee Management API allows users to create, retrieve, update, delete, and search employee records. It uses SQLAlchemy for database operations and SQLite for local data storage.

## Features

- Create employee records
- Retrieve all employees
- Retrieve an employee by ID
- Update employee information
- Delete employee records
- Search employees by name or department
- Validate incoming employee data
- Handle duplicate email addresses
- Handle missing employee records
- Automated API tests using Pytest

## Technologies Used

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Pytest
- Uvicorn
- Git and GitHub

## Project Structure

```text
employee-management-api/
│
├── database/
│   └── connection.py
│
├── models/
│   └── employee.py
│
├── routes/
│   └── employees.py
│
├── tests/
│   └── test_employees.py
│
├── main.py
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate into the project directory:

```bash
cd employee-management-api
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
uvicorn main:app --reload
```

## API Documentation

Once the application is running, open:

- http://127.0.0.1:8000/docs

## Run Automated Tests

```bash
pytest -v
```

## Database

The application uses SQLite for local development. SQLAlchemy manages database operations.

## Project Status

Core CRUD operations, employee search, and automated tests have been implemented and tested.
## Project Outputs

### 1. Swagger API Documentation
![Swagger UI](outputs/swagger-ui.png)

### 2. Create Employee
![Create Employee](outputs/create-employee.png)

### 3. Retrieve All Employees
![Get Employees](outputs/get-employees.png)

### 4. Update Employee
![Update Employee](outputs/update-employee.png)

### 5. Search Employee by Department
![Search Employee](outputs/search-employee.png)

### 6. Delete Employee
![Delete Employee](outputs/delete-employee.png)

### 7. Automated Testing Results
![Pytest Results](outputs/pytest-results.png)
