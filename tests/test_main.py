import pytest

from fastapi.testclient import TestClient

from app.main import app
# from app.routers.students import students




client = TestClient(app)

@pytest.fixture
def 

def test_get_missing_student():
    response = client.get("students/99")

    assert response.status_code == 404
    assert response.json() == {
        "detail": "student not found"
    }

def test_get_existing_student():
    response = client.get("students/4")

    assert response.status_code == 200
    assert response.json() == {
        "id": 4,
    "name": "Baddo",
    "course": "Music"
    }


def test_post_student():
    response = client.post(
        "/students",
        json={
            "name": "Amina Bello",
            "course": "Python"
        }
    )

    assert response.status_code == 201
    assert response.json() == {
    "id": 3,
    "name": "Amina Bello",
    "course": "Python"
    }

    current_collection = client.get("/students")
    assert len(current_collection.json()) == 3
   

def test_get_student_after_post():

    response = client.post(
        "/students",
        json={
            "name": "Amina Bello",
            "course": "Python"
        }
    )

    assert response.status_code == 201

    get_response = client.get("/students")

    assert get_response.status_code == 200

    users = get_response.json()

    assert any(user['name'] == "Amina Bello" and  user['course'] == "Python" for user in users)


def test_post_student_empty_string_or_white_space():
    before_response = client.get("/students")

    students_before = before_response.json()
    total_students_before_post = len(students_before)

    response = client.post(
        "/students",
        json={
            "name": "   ",
            "course": "Python"
        }
    )


    assert response.status_code == 422

    after_response = client.get("/students")
    students_after = after_response.json()

    total_students_after_post = len(students_after)

    assert total_students_before_post == total_students_after_post

def test_patch_student():
    response = client.patch(
        "/students/2",
        json={
            "course": "Python"
        }
    )

    assert response.status_code == 200

    updated_students = response.json()

    assert updated_students == {
            "id": 2,
            "name": "Yusuf",
            "course": "Python"
        }

# def test_patch_for_nonexistent_student():
#     response = client.patch(
#         "/students/99",
#         json={
#             "course": "Python"
#         }
#     )

#     assert response.status_code == 404

#     assert response.json() == {
#         "detail": "student not found"
#     }


# def test_patch_rejects_unexpected_field():
#     before_response = client.get("/students/2")
#     students_before = before_response.json() 

#     response = client.patch(
#         "/students/2",
#         json={
#     "course": "Python",
#     "age": 26
# }
#     )

#     assert response.status_code == 422

#     after_response = client.get("/students/2")
#     students_after = after_response.json()

#     assert students_before == students_after


# def test_patch_rejects_empty_request_body():
#     before_response = client.get("/students")
#     students_before = before_response.json()
#     assert before_response.status_code == 200


#     response = client.patch(
#         "/students/2",
#         json={}
#         )

#     assert response.status_code == 422

#     after_response = client.get("/students")
#     students_after = after_response.json()
#     assert after_response.status_code == 200

#     assert students_before == students_after

# def test_patch_rejects_null_value():
#     before_response = client.get("/students")
#     students_before = before_response.json()

#     assert before_response.status_code == 200

#     response = client.patch(
#         "/students/2",
#         json={
#     "course": None
# }
#     )

#     assert response.status_code == 422

#     after_response = client.get("/students")
#     students_after = after_response.json()
#     assert after_response.status_code == 200

#     assert students_before == students_after


def test_delete_student():
    response = client.delete("/students/2")

    assert response.status_code == 204
    assert response.content == b""

    after_response = client.get("/students/2")
    assert after_response.status_code == 404


def test_delete_nonexistent_student():
    response = client.delete("/students/99")

    assert response.status_code == 404
    assert response.json() == {
        "detail": "student not found"
    }

@pytest.mark.parametrize(
    "payload",
    [
        {},
        {"course": None},
        {"course": "Python", "age": 26},
    ]
)
def test_invalid_patch_requests(payload):
    before_response = client.get("/students")
    students_before = before_response.json()

    response = client.patch(
        "/students/2",
     json=payload
     )

    assert response.status_code == 422

    after_response = client.get("/students")
    students_after = after_response.json()

    assert students_before == students_after