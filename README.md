# Student Management API

The Student Management API is a RESTful API built with FastAPI and SQLite for managing student records.

It allows users to create student records, retrieve all students, retrieve individual students using their unique IDs, update existing records, and delete student records.

## Features

- Create new student records.
- Retrieve all registered students.
- Retrieve a student by their unique ID.
- Update existing student information.
- Delete student records.
- Validate incoming request data.
- Handle invalid requests and missing student records.
- Store student information using SQLite.
- Automated testing with Pytest.

## Technologies Used

- **Python** — Core programming language.
- **FastAPI** — Web framework for building the REST API.
- **SQLite** — Relational database for storing student records.
- **Pydantic** — Request data validation.
- **Pytest** — Automated testing.
- **pathlib** — File and database path management.

## API Endpoints

| Operation                | HTTP Method | Endpoint                 |
| ------------------------ | ----------- | ------------------------ |
| Create a student         | POST        | `/students`              |
| Retrieve all students    | GET         | `/students`              |
| Retrieve a student by ID | GET         | `/students/{student_id}` |
| Update a student         | PATCH       | `/students/{student_id}` |
| Delete a student         | DELETE      | `/students/{student_id}` |

### Example Request

Create a student:

**POST** `/students`

Request body:

```json
{
    "name": "Yusuf",
    "course": "Python"
}
```

Successful response:

```json
{
    "status": "Student Successfully Created"
}
```

### Example Error Responses

Student not found:

```json
{
    "detail": "student not found"
}
```

Invalid request data returns HTTP `422 Unprocessable Entity`.

## Installation and Setup

Tested with Python 3.12

### 1. Clone the repository

```bash
git clone https://github.com/SuffyEko/student-management-api.git
```

### 2. Navigate into the project directory

```bash
cd student-management-api
```

### 3. Create a virtual environment

```bash
python3 -m venv .venv
```

### 4. Activate the virtual environment

```bash
source .venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

Start the development server using:

```bash
uvicorn app.main:app --reload
```

Once the server starts, the application will be available at:

- **API root:** [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
- **Swagger UI:** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **ReDoc:** [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

FastAPI automatically generates interactive API documentation, allowing users to explore and test the available endpoints.

## Running Tests

This project uses Pytest for automated testing.

With the virtual environment activated and `requirements.txt` already installed,
install the test dependencies:

```bash
python -m pip install pytest==9.2.0 httpx2==2.16.0
```

Run the complete test suite:

```bash
python -m pytest -vv
```

Run integration tests:

```bash
python -m pytest -vv tests/test_main.py
```

Run CRUD tests:

```bash
python -m pytest -vv tests/test_crud.py
```

The tests cover:

- Database operations.
- API endpoint functionality.
- Request validation.
- Error handling.
- Data persistence.
- Successful and unsuccessful CRUD operations.

## Database

The application uses SQLite to store student records.

Each student record contains:

| Field    | Description               |
| -------- | ------------------------- |
| `id`     | Unique student identifier |
| `name`   | Student's name            |
| `course` | Student's course of study |

The database uses primary key constraints and validation checks to prevent empty student names and course values.

## Project Structure

```text
student-management-api/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   │
│   ├── crud/
│   │   ├── __init__.py
│   │   └── students.py
│   │
│   ├── routers/
│   │   ├── __init__.py
│   │   └── students.py
│   │
│   └── schemas/
│       └── student.py
│
├── tests/
│   ├── __init__.py
│   ├── test_main.py
│   └── test_crud.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Author

**Olawale Adetunji**

GitHub: [https://github.com/SuffyEko](https://github.com/SuffyEko)

## Repository

[https://github.com/SuffyEko/student-management-api](https://github.com/SuffyEko/student-management-api)
