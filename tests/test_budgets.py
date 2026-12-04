def test_create_budget(client):
    client.post(
        "/auth/register",
        json={
            "full_name": "Budget Tester",
            "email": "budget@example.com",
            "password": "TestPassword123"
        }
    )

    login = client.post(
        "/auth/login",
        data={
            "username": "budget@example.com",
            "password": "TestPassword123"
        }
    )

    token = login.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    response = client.post(
        "/budgets/",
        headers=headers,
        json={
            "category": "Food",
            "amount": 5000,
            "month": "2026-12-01"
        }
    )

    assert response.status_code == 201
    assert response.json()["category"] == "Food"


def test_unauthorized_budget_access(client):
    response = client.get("/budgets/")
    assert response.status_code == 401


def test_budget_over_spending_status(client):
    # Register and log in
    client.post("/auth/register", json={
        "full_name": "Budget Tester",
        "email": "overbudget@example.com",
        "password": "TestPassword123"
    })

    login = client.post("/auth/login", data={
        "username": "overbudget@example.com",
        "password": "TestPassword123"
    })

    token = login.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Create an expense of 6000
    expense_response = client.post(
        "/expenses/",
        headers=headers,
        json={
            "title": "Monthly Shopping",
            "amount": 6000,
            "category": "Food",
            "expense_date": "2026-12-04"
        }
    )
    assert expense_response.status_code == 201

    # Set a monthly budget of 5000
    budget_response = client.post(
        "/budgets/",
        headers=headers,
        json={
            "category": "Food",
            "amount": 5000,
            "month": "2026-12-01"
        }
    )
    assert budget_response.status_code == 201

    budget_id = budget_response.json()["id"]

    # Check budget status
    response = client.get(
        f"/budgets/{budget_id}/status",
        headers=headers
    )

    assert response.status_code == 200
    assert float(response.json()["spent"]) == 6000.0
    assert float(response.json()["remaining"]) == -1000.0
    assert response.json()["is_over_budget"] is True


def test_nonexistent_budget_id(client):
    client.post("/auth/register", json={
        "full_name": "Missing Budget Tester",
        "email": "missingbudget@example.com",
        "password": "TestPassword123"
    })

    login = client.post("/auth/login", data={
        "username": "missingbudget@example.com",
        "password": "TestPassword123"
    })

    token = login.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    response = client.get(
        "/budgets/999999",
        headers=headers
    )

    assert response.status_code == 404


def test_duplicate_budget_creation(client):
    client.post("/auth/register", json={
        "full_name": "Duplicate Budget Tester",
        "email": "duplicatebudget@example.com",
        "password": "TestPassword123"
    })

    login = client.post("/auth/login", data={
        "username": "duplicatebudget@example.com",
        "password": "TestPassword123"
    })

    token = login.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    payload = {
        "category": "Food",
        "amount": 5000,
        "month": "2026-12-01"
    }

    first_response = client.post(
        "/budgets/",
        headers=headers,
        json=payload
    )

    assert first_response.status_code == 201

    second_response = client.post(
        "/budgets/",
        headers=headers,
        json=payload
    )

    assert second_response.status_code == 409
