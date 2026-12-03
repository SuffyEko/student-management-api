## API Documentation

FastAPI automatically generates interactive API documentation.

After starting the application, visit:

- **Swagger UI:** `http://127.0.0.1:8000/docs`
- **ReDoc:** `http://127.0.0.1:8000/redoc`

Use these interfaces to explore and test the available endpoints.

## Running Tests

This project uses Pytest for automated testing.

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

The tests cover database operations, API endpoints, request validation, error handling, and data persistence.

## Database

The application uses SQLite to store student records.

Each student record contains:

- `id` — Unique student identifier.
- `name` — Student's name.
- `course` — Student's course of study.

The database table enforces constraints to prevent empty student names and course values.

## Project Structure

```text
student-management-api/
├── app/
│   ├── crud/
│   │   └── students.py
│   ├── routers/
│   │   └── students.py
│   ├── schemas/
│   │   └── student.py
│   ├── database.py
│   └── main.py
├── tests/
│   ├── test_main.py
│   └── test_crud.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Author

**Olawale Adetunji**

GitHub: https://github.com/SuffyEko