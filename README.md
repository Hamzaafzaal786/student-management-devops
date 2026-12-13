
# Student Management System

A web-based Student Management System developed using Python, Flask, and SQLite as part of the DevOps Assignment.

## Technologies Used

- Python
- Flask
- SQLite
- Git and GitHub

## Features

- Add new students
- View student records
- Update student information
- Delete student records
- Search students by name, email, or registration number

## Project Structure

```text
student-management-devops/
├── app/
│   ├── __init__.py
│   ├── database.py
│   └── routes.py
├── templates/
│   ├── index.html
│   └── edit.html
├── tests/
├── run.py
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
python run.py
```

Open the application in your browser:

http://127.0.0.1:5000

## Database

The application uses SQLite to store student records.
