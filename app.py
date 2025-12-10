'''
    GOMEZ, Frank Dweezel D.
    Python
    1:30 - 3:00 MW
    School management system v1.1
'''

from dbhelper import *
from os import system

def show_mainmenu() -> None:
    system('cls')
    print("MAIN MENU")
    print("1. Student Management")
    print("2. Course Management")
    print("0. Quit/End")
    print("---------------------------")

def students_menu() -> None:
    option = -1
    while option != 0:
        system('cls')
        print("STUDENT MENU")
        print("1. Add Student")
        print("2. Find Student")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Display All Students")
        print("0. Back to main menu")
        print("---------------------------")

        try:
            option = int(input("Enter Option (0..5): "))
            match option:
                case 1:
                    add_student()
                case 2:
                    find_student()
                case 3:
                    update_student()
                case 4:
                    delete_student()
                case 5:
                    display_students()
                case 0:
                    print("\nReturning to Main Menu...")
                case _:
                    print("\nInvalid Option")
        except ValueError:
            print("Please enter a valid option.")
        input("\nPress any key to continue...")

def add_student() -> None:
    try:
        system('cls')
        print("STUDENT MENU")
        print("Add Student")
        print("---------------------------")

        while True:
            idno = input("STUDENT IDNO: ")
            if find_record('students', idno=idno):
                print("Error: Student IDNO already exists. Please enter a unique IDNO.")
            else:
                break

        lastname = input("LASTNAME: ")
        firstname = input("FIRSTNAME: ")
        course_id = input("COURSE ID (Optional): ")
        level = input("LEVEL (Optional): ")

        if add_record('students', idno=idno, lastname=lastname, firstname=firstname, course_id=course_id, level=level):
            print("\nStudent added successfully.")
        else:
            print("Failed to add new student.")
    except Exception as e:
        print(f"Error: {e}")

def find_student() -> None:
    try:
        system('cls')
        print("STUDENT MENU")
        print("Find Student")
        print("---------------------------")
        idno = input("STUDENT IDNO: ")
        student = find_record('students', idno=idno)
        if student:
            print("\n- STUDENT FOUND -")
            print(f"STUDENT ID:    {student[0]}")
            print(f"STUDENT IDNO:  {student[1]}")
            print(f"LASTNAME:      {student[2]}")
            print(f"FIRSTNAME:     {student[3]}")
            print(f"COURSE ID:     {student[4]}")
            print(f"LEVEL:         {student[5]}")
        else:
            print("Student not found.")
    except Exception as e:
        print(f"Error: {e}")

def update_student() -> None:
    try:
        system('cls')
        print("STUDENT MENU")
        print("Update Student")
        print("---------------------------")
        idno = input("STUDENT IDNO: ")
        student = find_record('students', idno=idno)
        if student:
            print("\n- STUDENT FOUND -")
            print(f"STUDENT ID:    {student[0]}")
            print(f"STUDENT IDNO:  {student[1]}")
            print(f"LASTNAME:      {student[2]}")
            print(f"FIRSTNAME:     {student[3]}")
            print(f"COURSE ID:     {student[4]}")
            print(f"LEVEL:         {student[5]}")

            confirm = input("Do you really want to UPDATE this student (Y/N)?: ").upper()
            if confirm == 'Y':
                lastname = input("LASTNAME: ")
                firstname = input("FIRSTNAME: ")
                course_id = input("COURSE ID: ")  # Updated from course_code to course_id
                level = input("LEVEL: ")

                if update_record('students', idno=idno, lastname=lastname, firstname=firstname, course_id=course_id, level=level):
                    print("\nStudent Successfully UPDATED !!!")
                else:
                    print("Failed to update student.")
            else:
                print("Update Cancelled.")
        else:
            print("Student not found.")
    except Exception as e:
        print(f"Error: {e}")


def delete_student() -> None:
    try:
        system('cls')
        print("STUDENT MENU")
        print("Delete Student")
        print("---------------------------")
        idno = input("STUDENT IDNO: ")
        student = find_record('students', idno=idno)
        if student:
            print("\n- STUDENT FOUND -")
            print(f"STUDENT ID:    {student[0]}")
            print(f"STUDENT IDNO:  {student[1]}")
            print(f"LASTNAME:      {student[2]}")
            print(f"FIRSTNAME:     {student[3]}")
            print(f"COURSE ID:     {student[4]}")
            print(f"LEVEL:         {student[5]}")

            confirm = input("Do you really want to DELETE this student (Y/N)?: ").upper()
            if confirm == 'Y':
                if delete_record('students', idno=idno):
                    print("Student Successfully removed !!!")
                else:
                    print("Failed to delete student.")
            else:
                print("Deletion Cancelled.")
        else:
            print("Student not found.")
    except Exception as e:
        print(f"Error: {e}")

def display_students() -> None:
    system('cls')
    print("STUDENT LIST")
    print("student_id  idno  lastname  firstname  course_id  level")
    print("----------  ----  --------  ---------  ---------  -----")

    students = find_all_records('students')
    for student in students:
        print(f"{student[0] or '':<10}  {student[1] or '':<5}  {student[2] or '':<8}  {student[3] or '':<9}  {student[4] or '':<9}  {student[5] or ''}")
    
    input("\nPress any key to continue...")

def courses_menu() -> None:
    option = -1
    while option != 0:
        system('cls')
        print("COURSE MENU")
        print("1. Add Course")
        print("2. Find Course")
        print("3. Update Course")
        print("4. Delete Course")
        print("5. Display All Courses")
        print("0. Back to main menu")
        print("---------------------------")

        try:
            option = int(input("Enter Option (0..5): "))
            match option:
                case 1:
                    add_course()
                case 2:
                    find_course()
                case 3:
                    update_course()
                case 4:
                    delete_course()
                case 5:
                    display_courses()
                case 0:
                    print("\nReturning to Main Menu...")
                case _:
                    print("\nInvalid Option")
        except ValueError:
            print("Please enter a valid option.")
        input("\nPress any key to continue...")

def display_courses() -> None:
    system('cls')
    print("COURSE LIST")
    print("course_id  course_code  course_name")
    print("---------  -----------  ---------------------------------------------")

    courses = find_all_records('courses')
    for course in courses:
        print(f"{course[0]:<9}  {course[1]:<11}  {course[2]}")

    input("\nPress any key to continue...")

def find_course() -> None:
    try:
        system('cls')
        print("COURSE MENU")
        print("Find Course")
        print("---------------------------")
        course_code = input("COURSE CODE: ")
        course = find_record('courses', course_code=course_code)
        
        if course:
            print("\n- COURSE FOUND -")
            print(f"COURSE ID:     {course[0]}")
            print(f"COURSE CODE:   {course[1]}")
            print(f"COURSE NAME:   {course[2]}")
        else:
            print("Course not found.")
    except Exception as e:
        print(f"Error: {e}")

def add_course() -> None:
    try:
        system('cls')
        print("COURSE MENU")
        print("Add Course")
        print("---------------------------")

        course_code = input("COURSE CODE: ")
        course_name = input("COURSE NAME: ")

        if add_record('courses', course_code=course_code, course_name=course_name):
            print("\nCourse added successfully.")
        else:
            print("Failed to add new course.")
    except Exception as e:
        print(f"Error: {e}")

def update_course() -> None:
    try:
        system('cls')
        print("COURSE MENU")
        print("Update Course")
        print("---------------------------")
        course_code = input("COURSE CODE: ")
        course = find_record('courses', course_code=course_code)
        if course:
            print("\n- COURSE FOUND -")
            print(f"COURSE ID:     {course[0]}")
            print(f"COURSE CODE:   {course[1]}")
            print(f"COURSE NAME:   {course[2]}")

            confirm = input("Do you really want to UPDATE this course (Y/N)?: ").upper()
            if confirm == 'Y':
                course_name = input("NEW COURSE NAME: ")

                if update_record('courses', course_code=course_code, course_name=course_name):
                    print("\nCourse Successfully UPDATED !!!")
                else:
                    print("Failed to update course.")
            else:
                print("Update Cancelled.")
        else:
            print("Course not found.")
    except Exception as e:
        print(f"Error: {e}")

def delete_course() -> None:
    try:
        system('cls')
        print("COURSE MENU")
        print("Delete Course")
        print("---------------------------")
        course_code = input("COURSE CODE: ")
        course = find_record('courses', course_code=course_code)
        if course:
            print("\n- COURSE FOUND -")
            print(f"COURSE ID:     {course[0]}")
            print(f"COURSE CODE:   {course[1]}")
            print(f"COURSE NAME:   {course[2]}")

            confirm = input("Do you really want to DELETE this course (Y/N)?: ").upper()
            if confirm == 'Y':
                if delete_record('courses', course_code=course_code):
                    print("Course Successfully removed !!!")
                else:
                    print("Failed to delete course.")
            else:
                print("Deletion Cancelled.")
        else:
            print("Course not found.")
    except Exception as e:
        print(f"Error: {e}")

def main() -> None:
    while True:
        show_mainmenu()
        try:
            option = int(input("Enter Option (0..2): "))
            match option:
                case 1:
                    students_menu()
                case 2:
                    courses_menu()
                case 0:
                    print("Thank you for using the School Management System!")
                    exit()
                case _:
                    print("Invalid option, please try again.")
        except ValueError:
            print("Please enter a valid option.")
        input("\nPress any key to continue...")

if __name__ == "__main__":
    main()
