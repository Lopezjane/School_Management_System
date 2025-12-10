'''
    Lopez, Jane
    Python
    1:30 - 3:00 MW
    School management system v1.1
'''

import sqlite3

conn = sqlite3.connect('school.db')

def create_tables() -> None:
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS students (
                        student_id INTEGER PRIMARY KEY AUTOINCREMENT,
                        idno TEXT UNIQUE NOT NULL,
                        lastname TEXT NOT NULL,
                        firstname TEXT NOT NULL,
                        course_id TEXT,
                        level TEXT)''')
    
    cursor.execute('''CREATE TABLE IF NOT EXISTS courses (
                        course_id INTEGER PRIMARY KEY AUTOINCREMENT,
                        course_code TEXT UNIQUE NOT NULL,
                        course_name TEXT NOT NULL)''')
    
    conn.commit()

def add_record(table: str, **kwargs) -> bool:
    cursor = conn.cursor()
    columns = ', '.join(kwargs.keys())
    placeholders = ', '.join('?' * len(kwargs))
    sql = f'INSERT INTO {table} ({columns}) VALUES ({placeholders})'
    try:
        cursor.execute(sql, tuple(kwargs.values()))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False

def find_record(table: str, **kwargs):
    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM {table} WHERE {' AND '.join([f'{key} = ?' for key in kwargs])}", tuple(kwargs.values()))
    return cursor.fetchone()  # Returns a single record as a tuple, or None if not found

def find_all_records(table: str):
    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM {table}")
    return cursor.fetchall()  # Returns a list of all records

def update_record(table: str, **kwargs) -> bool:
    cursor = conn.cursor()
    id_field = 'idno' if table == 'students' else 'course_code'
    id_value = kwargs.pop(id_field)
    set_clause = ', '.join([f'{key} = ?' for key in kwargs])
    sql = f'UPDATE {table} SET {set_clause} WHERE {id_field} = ?'
    try:
        cursor.execute(sql, (*kwargs.values(), id_value))
        conn.commit()
        return cursor.rowcount > 0  # Return True if a row was updated
    except Exception as e:
        print(f"Error: {e}")
        return False

def delete_record(table: str, **kwargs) -> bool:
    cursor = conn.cursor()
    id_field = 'idno' if table == 'students' else 'course_code'
    sql = f'DELETE FROM {table} WHERE {id_field} = ?'
    cursor.execute(sql, (kwargs[id_field],))
    conn.commit()
    return cursor.rowcount > 0  # Return True if a row was deleted

create_tables()
