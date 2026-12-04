def test_home(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Expense Tracker API"


def test_register_user(client):
    response = client.post(
        "/auth/register",
        json={
            "full_name": "Test User",
            "email": "test@example.com",
            "password": "TestPassword123"
        }
    )
    assert response.status_code == 200
    assert response.json()["email"] == "test@example.com"
    assert "password_hash" not in response.json()


def test_duplicate_registration(client):
    payload = {
        "full_name": "Test User",
        "email": "duplicate@example.com",
        "password": "TestPassword123"
    }

    client.post("/auth/register", json=payload)
    response = client.post("/auth/register", json=payload)

    assert response.status_code == 409


def test_invalid_login(client):
    response = client.post(
        "/auth/login",
        data={
            "username": "unknown@example.com",
            "password": "WrongPassword123"
        }
    )
    assert response.status_code == 401