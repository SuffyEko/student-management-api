import sqlite3

from app.database import get_connection


def create_student(name, course, database_path=None):
    connection = get_connection(database_path)
    
    try:

        cursor = connection.cursor()

        command = '''
        INSERT INTO students (name, course)
        VALUES (?, ?)
        '''

        cursor.execute(command, (name, course))
        connection.commit()
    except sqlite3.Error:
        connection.rollback()
        raise
    finally:
        connection.close()

def get_students(database_path=None):
    connection = get_connection(database_path)
 
    try:
        cursor = connection.cursor()

        command = '''
        SELECT * FROM students
        '''

        cursor.execute(command)

        results = cursor.fetchall()
        return results
    except sqlite3.Error:
        raise
    finally:
        connection.close()
    

def get_student_by_id(student_id, database_path=None):
    connection = get_connection(database_path)

    try:
        cursor = connection.cursor()

        command = '''
        SELECT * FROM students
        WHERE id = ?
        '''

        cursor.execute(command, (student_id, ))
        result = cursor.fetchone()
        return result
    except sqlite3.Error:
        raise
    finally:
        connection.close()


def update_student(student_id, name, course, database_path=None):
    connection = get_connection(database_path)

    try:
        cursor = connection.cursor()

        command = '''
        UPDATE students SET name = ?, course = ?
        WHERE id  = ?
        '''
        cursor.execute(command, (name, course, student_id))

        connection.commit()
        return cursor.rowcount
    except sqlite3.Error:
        connection.rollback()
        raise
    finally:
        connection.close()

def delete_student(student_id, database_path=None):
    connection = get_connection(database_path)

    try:
        cursor = connection.cursor()

        command = '''
        DELETE FROM students
        WHERE id = ?
        '''

        cursor.execute(command, (student_id,))
        connection.commit()
        return cursor.rowcount
    except sqlite3.Error:
        connection.rollback()
        raise
    finally:
        connection.close()

