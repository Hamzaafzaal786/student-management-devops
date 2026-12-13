
import pytest
from app import create_app


@pytest.fixture
def client(tmp_path):
    db_path = tmp_path / "test_students.db"

    app = create_app({
        "TESTING": True,
        "DATABASE": str(db_path),
        "SECRET_KEY": "test-secret"
    })

    with app.test_client() as client:
        yield client


def add_student(client, name="Ali Ahmed",
                email="ali@example.com",
                department="Computer Science",
                registration_number="BU-001"):

    return client.post("/", data={
        "name": name,
        "email": email,
        "department": department,
        "registration_number": registration_number
    }, follow_redirects=True)


def test_homepage_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Student Management System" in response.data


def test_add_student(client):
    response = add_student(client)

    assert response.status_code == 200
    assert b"Ali Ahmed" in response.data
    assert b"ali@example.com" in response.data


def test_view_students(client):
    add_student(client)

    response = client.get("/")

    assert response.status_code == 200
    assert b"Ali Ahmed" in response.data


def test_update_student(client):
    add_student(client)

    # Find the student ID through the edit page.
    response = client.get("/edit/1")
    assert response.status_code == 200

    response = client.post("/edit/1", data={
        "name": "Ali Updated",
        "email": "ali.updated@example.com",
        "department": "Software Engineering",
        "registration_number": "BU-001"
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b"Ali Updated" in response.data
    assert b"ali.updated@example.com" in response.data


def test_delete_student(client):
    add_student(client)

    response = client.post("/delete/1", follow_redirects=True)

    assert response.status_code == 200
    assert b"Ali Ahmed" not in response.data


def test_search_student(client):
    add_student(client)

    response = client.get("/?search=Ali")

    assert response.status_code == 200
    assert b"Ali Ahmed" in response.data

    response = client.get("/?search=NotExistingStudent")

    assert response.status_code == 200
    assert b"Ali Ahmed" not in response.data
