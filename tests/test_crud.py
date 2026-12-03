import pytest
import tempfile
from app.crud.students import create_student, get_student_by_id, get_students, update_student, delete_student

from pathlib import Path 

from app.database import get_connection

@pytest.fixture()
def create_test_path():
    with tempfile.TemporaryDirectory() as temp_dir:
        test_path = Path(temp_dir) / "test.db"
        yield test_path

@pytest.fixture()
def db_connection_and_creation(create_test_path):
    
    connection = get_connection(create_test_path)
    cursor = connection.cursor()

    command = '''
        CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL CHECK(LENGTH(TRIM(name)) > 0),
        course TEXT NOT NULL CHECK(LENGTH(TRIM(course)) > 0)
        )
        '''

    cursor.execute(command)
    connection.commit()

    yield connection
         
    connection.close()


def test_database_connection(db_connection_and_creation):
    connection = db_connection_and_creation
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM students')
    result = cursor.fetchall()
    assert result == []

def test_create_student(db_connection_and_creation, create_test_path):
    create_student('Grace', 'Python', create_test_path)
    connection = db_connection_and_creation
    cursor = connection.cursor()
    cursor.execute('SELECT name FROM students')
    result = cursor.fetchone()
    
    assert result == ('Grace',)

def test_get_student_by_id(db_connection_and_creation, create_test_path):
    connection = db_connection_and_creation

    cursor = connection.cursor()

    cursor.execute("INSERT INTO students(name, course) VALUES('Ojo', 'API')")
    connection.commit()

    cursor.execute("SELECT id FROM students WHERE name='Ojo' ")
    ids = cursor.fetchone()

    number = ids[0]


    result = get_student_by_id(number, create_test_path)
    assert result == (1, 'Ojo', 'API')

    invalid_student = get_student_by_id(99, create_test_path)
    assert  invalid_student is None


def test_get_students(db_connection_and_creation, create_test_path):
    connection = db_connection_and_creation

    cursor = connection.cursor()

    command1 = '''
    INSERT INTO students(name, course)
    VALUES ('Olawale', 'Frontend')
    '''
    command2 = '''
    INSERT INTO students(name, course)
    VALUES ('Faree', 'Machine Learning')
    '''

    command3 = '''
    INSERT INTO students(name, course)
    VALUES ('Abdul', 'Cloud Computing')
    '''

    cursor.execute(command1)
    cursor.execute(command2)
    cursor.execute(command3)

    connection.commit()

    result = get_students(create_test_path)

    assert result == [(1, 'Olawale', 'Frontend'), (2, 'Faree', 'Machine Learning'), (3, 'Abdul', 'Cloud Computing')]

def test_update_student(db_connection_and_creation, create_test_path):
    connection = db_connection_and_creation

    cursor = connection.cursor()

    command = '''
    INSERT INTO students(name, course)
    VALUES('Grace', 'Python')
    '''

    cursor.execute(command)

    connection.commit()

    cursor.execute("SELECT id FROM students WHERE name='Grace'")

    result = cursor.fetchone()

    get_id = result[0]

    row_counts = update_student(get_id, 'Olawale', 'Backend Development', create_test_path)

    fake_row_counts = update_student(99, 'Dummy', 'Dummy course', create_test_path)

    updated_info = get_student_by_id(get_id, create_test_path)

    assert updated_info == (1, 'Olawale', 'Backend Development')
    assert row_counts == 1
    assert fake_row_counts == 0


def test_delete_student(db_connection_and_creation, create_test_path):
    connection = db_connection_and_creation

    cursor = connection.cursor()

    command = '''
    INSERT INTO students (name, course)
    VALUES ('Grace', 'Python')
    '''
    cursor.execute(command)

    connection.commit()

    command = '''
    SELECT id FROM students
    WHERE name='Grace'
    '''

    cursor.execute(command)

    get_id = cursor.fetchone()

    row_counts = delete_student(get_id[0], create_test_path)
    students = get_students(create_test_path)
    assert row_counts == 1
    assert students == []