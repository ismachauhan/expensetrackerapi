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



def test_login_with_wrong_password(client):
    # Register a user
    client.post("/auth/register", json={
        "full_name": "Login Tester",
        "email": "wrongpass@example.com",
        "password": "CorrectPassword123"
    })

    # Attempt login with incorrect password
    response = client.post("/auth/login", data={
        "username": "wrongpass@example.com",
        "password": "IncorrectPassword123"
    })

    assert response.status_code == 401


def test_invalid_jwt_token(client):
    headers = {
        "Authorization": "Bearer invalid.token.here"
    }

    response = client.get("/auth/me", headers=headers)

    assert response.status_code == 401
