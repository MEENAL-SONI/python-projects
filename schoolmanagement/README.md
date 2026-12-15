# School Management System (Python + MySQL)

A console program to manage student records and staff records in a MySQL database.

## Features
- Add, search, delete and display students
- Add, search, delete and display staff
- Update student marks and staff salary

## Requirements
- Python 3
- MySQL Server, running on localhost
- A database named `annes_school` with two tables:
  - `annes_students` (roll, name, class, gender, marks)
  - `annes_staff` (id, sname, gender, department, salary)

## How to run
1. Install the connector: `pip install mysql-connector-python`
2. Run: `python schoolmanagement.py`
3. Type your MySQL password when asked.

Note: the database and tables must be created before running. Passwords are not stored in the code.
