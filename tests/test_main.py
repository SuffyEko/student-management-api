import pytest
import sqlite3

from fastapi.testclient import TestClient

from app.main import app
from app.database import get_database_path




client = TestClient(app)


@pytest.fixture(autouse=True)
def test_database(tmp_path):
    db_file = tmp_path / "students_test.db"
    conn = sqlite3.connect(db_file)

    try:
    
        cursor = conn.cursor()
        command1 = '''
        CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL CHECK(LENGTH(TRIM(name)) > 0),
        course TEXT NOT NULL CHECK(LENGTH(TRIM(course)) > 0)
        )
        '''

        command2 = '''
        INSERT INTO students(name, course)
        VALUES ('Yusuf', 'Python')
        '''
        command3 = '''
        INSERT INTO students(name, course)
        VALUES ('Amina', 'Backend')
        '''

        command4 = '''
        INSERT INTO students(name, course)
        VALUES ('Baddo', 'Music')
        '''

        cursor.execute(command1)
        cursor.execute(command2)
        cursor.execute(command3)
        cursor.execute(command4)

        conn.commit()
        def override_get_db():
            yield db_file
    
        app.dependency_overrides[get_database_path] = override_get_db

        yield 

    finally:
        app.dependency_overrides.clear()
        conn.close()




def test_get_missing_student():
    response = client.get("/students/99")

    assert response.status_code == 404
    assert response.json() == {
        "detail": "student not found"
    }

def test_get_invalid_student():
    response = client.get("/students/abc")

    assert response.status_code == 422


def test_get_students():
    response =  client.get("/students")

    assert response.status_code == 200
    assert response.json() == [[1,'Yusuf', 'Python'], [2, 'Amina', 'Backend'], [3, 'Baddo', 'Music']]

def test_get_existing_student():
    response = client.get("/students/3")

    assert response.status_code == 200
    assert response.json() == [3, 'Baddo', 'Music']


def test_post_student():
    response = client.post(
        "/students", json={
            'name': 'ola',
            'course': 'pytest'
        }
    )

    assert response.status_code == 201
    assert response.json() == {"status": "Student Successfully Created"}


def test_get_student_after_post():
    response = client.post("/students",
    json={
        'name': 'taiye',
        'course': 'algorithm' 
    }
    )

    after_response = client.get("/students")
    
    assert response.status_code == 201
    assert response.json() == {"status": "Student Successfully Created"}
    assert after_response.status_code == 200
    assert [4, 'taiye', 'algorithm'] in after_response.json()

@pytest.mark.parametrize(
    "payload",
    [
        {'name': ''},
        {'name': ' '},
        {'course': ''},
        {'course': ' '},
        {},
        {'name': None},
        {'course': None}
    ]
)
def test_post_rejects_invalid_requests(payload):
    before_response = client.get("/students")
    
    response = client.post(
        "/students",
        json=payload
    )

    after_response = client.get("/students")
    assert after_response.status_code == 200
    assert len(after_response.json()) == 3

    assert before_response.status_code == 200
    assert len(before_response.json()) == 3


    assert response.status_code == 422
    assert before_response.json() == after_response.json()

@pytest.mark.parametrize(
    "payload", [
        {},
        {'name': ''},
        {'name': ' '},
        {'course': ''},
        {'course': ' '},
        {'name': None},
        {'course': None}
    ]
)
def test_invalid_patch_student(payload):
    before_response = client.get("/students")

    response = client.patch(
        "/students/1",
        json=payload
    )

    after_response = client.get("/students")


    assert response.status_code == 422
    assert before_response.json() == after_response.json()
    assert before_response.status_code == 200
    assert after_response.status_code ==200
    

def test_patch_for_nonexistent_student():
    response = client.patch(
        "/students/99",
        json={
            "course": "Python"
        }
    )

    assert response.status_code == 404

    assert response.json() == {
        "detail": "student not found"
    }

def test_patch_for_invalid_student():
    response = client.patch(
        "/students/abc",
        json={
            "course": "Python"
        }
    )

    assert response.status_code == 422


def test_patch_student():
    get_response_before = client.get("/students/2")
    assert get_response_before.status_code == 200
    assert get_response_before.json() == [2, "Amina", "Backend"]

    patch_response = client.patch(
        "/students/2",
        json={'course': 'Python'}
        )

    assert patch_response.status_code == 200
    assert patch_response.json() == {"status": "student 2 has been updated"}


    get_response_after = client.get("/students/2")
    assert get_response_after.status_code == 200
    assert get_response_after.json() == [2, "Amina", "Python"]



def test_delete_student():
    before_response = client.get("/students/3")
    assert before_response.status_code == 200
    assert before_response.json() == [3, "Baddo", "Music"]

    response = client.delete("/students/3")
    assert response.status_code == 204
    assert response.content == b""

    after_response = client.get("/students/3")
    assert after_response.status_code == 404
    assert after_response.json() == {"detail":"student not found"}

def test_delete_nonexistent_student():
    before_response = client.get("/students")
    assert before_response.status_code == 200

    response = client.delete("/students/99")
    assert response.status_code == 404
    assert response.json() == {"detail":"student not found"}

    after_response = client.get("/students")
    assert after_response.status_code == 200

    assert before_response.json() == after_response.json()

def test_delete_invalid_student():
    before_response = client.get("/students")
    assert before_response.status_code == 200
    

    response = client.delete("/students/abc")
    assert response.status_code == 422
    
    after_response = client.get("/students")
    assert after_response.status_code == 200

    assert before_response.json() == after_response.json()

def test_unexpected_patch_fields():
    get_response_before = client.get("/students/2")
    assert get_response_before.status_code == 200
    assert get_response_before.json() == [2, "Amina", "Backend"]

    patch_response = client.patch(
        "/students/2",
        json={'age': 10}
        )

    assert patch_response.status_code == 422


    get_response_after = client.get("/students/2")
    assert get_response_after.status_code == 200
    assert get_response_after.json() == [2, "Amina", "Backend"]

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "My API is running"}

def test_about():
    response = client.get("/about")
    assert response.status_code == 200
    assert response.json() == {
        "name": "student-management-api",
        "purpose": "Manage student records",
        "version": "1.0.0"
    }