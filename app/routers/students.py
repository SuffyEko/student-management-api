from fastapi import APIRouter, HTTPException, Depends
from typing import Annotated
from pathlib import Path

from app.crud.students import create_student as create_a_student, get_students as fetch_students, get_student_by_id, update_student as update_a_student, delete_student as delete_a_student
from app.schemas.student import StudentCreate, UpdateStudent
from app.database import get_database_path
router = APIRouter()

db_path_annot = Annotated[Path, Depends(get_database_path)]

@router.get("/students")
def get_students(db_path: db_path_annot):
    students = fetch_students(db_path)
    return students

@router.get("/students/{student_id}")
def get_student(student_id: int, db_path: db_path_annot):
    student = get_student_by_id(student_id, db_path)

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="student not found"
        )

    return student

@router.post("/students", status_code=201)
def create_student(student_data: StudentCreate, db_path: db_path_annot):
    create_a_student(student_data.name, student_data.course, db_path)
    return {"status": "Student Successfully Created"}


@router.patch("/students/{student_id}")
def update_student(student_id: int, student_data: UpdateStudent, db_path: db_path_annot):
    existing_student = get_student_by_id(student_id, db_path)
    if existing_student is None:
        raise HTTPException(
            status_code=404,
            detail="student not found"
        )
    else:
        existing_name = existing_student[1]
        existing_course = existing_student[2]

    updates = student_data.model_dump(exclude_unset=True)

    if not updates:
        raise HTTPException(
            status_code=422,
            detail="At least one field must be provided"
        )

    if any(value is None for value in updates.values()):
        raise HTTPException(
            status_code=422,
            detail="Fields cannot be null"
        )

    student = update_a_student(student_id, updates.get('name', existing_name), updates.get('course', existing_course), db_path)
    if student == 0:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )


    return {"status": f"student {student_id} has been updated"}


@router.delete("/students/{student_id}", status_code=204)
def delete_student(student_id: int, db_path: db_path_annot):
    student = delete_a_student(student_id, db_path)

    if student == 0:
        raise HTTPException(
            status_code=404,
            detail="student not found"
        )



