def get_token(client):
    client.post(
        "/auth/register",
        json={
            "full_name": "Expense Tester",
            "email": "expense@example.com",
            "password": "TestPassword123"
        }
    )

    response = client.post(
        "/auth/login",
        data={
            "username": "expense@example.com",
            "password": "TestPassword123"
        }
    )

    return response.json()["access_token"]


def test_create_expense(client):
    token = get_token(client)

    response = client.post(
        "/expenses/",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "title": "Grocery",
            "amount": 500,
            "category": "Food",
            "description": "Weekly groceries",
            "expense_date": "2026-12-04"
        }
    )

    assert response.status_code == 201
    assert response.json()["title"] == "Grocery"


def test_unauthorized_expense_access(client):
    response = client.get("/expenses/")
    assert response.status_code == 401



def test_update_expense(client):
    token = get_token(client)
    headers = {"Authorization": f"Bearer {token}"}

    create_response = client.post(
        "/expenses/",
        headers=headers,
        json={
            "title": "Old Grocery",
            "amount": 500,
            "category": "Food",
            "expense_date": "2026-12-04"
        }
    )

    expense_id = create_response.json()["id"]

    response = client.patch(
        f"/expenses/{expense_id}",
        headers=headers,
        json={"title": "Updated Grocery", "amount": 750}
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Updated Grocery"
    assert float(response.json()["amount"]) == 750.0


def test_delete_expense(client):
    token = get_token(client)
    headers = {"Authorization": f"Bearer {token}"}

    create_response = client.post(
        "/expenses/",
        headers=headers,
        json={
            "title": "To Delete",
            "amount": 300,
            "category": "Shopping",
            "expense_date": "2026-12-04"
        }
    )

    expense_id = create_response.json()["id"]

    response = client.delete(
        f"/expenses/{expense_id}",
        headers=headers
    )

    
    assert response.status_code == 200

    get_response = client.get(
        "/expenses/",
        headers=headers
    )

    assert get_response.status_code == 200

    expense_ids = [
        expense["id"]
        for expense in get_response.json()["items"]
    ]

    assert expense_id not in expense_ids


def test_user_cannot_access_another_users_expense(client):
    # Create User A
    client.post("/auth/register", json={
        "full_name": "User A",
        "email": "usera@example.com",
        "password": "TestPassword123"
    })

    login_a = client.post("/auth/login", data={
        "username": "usera@example.com",
        "password": "TestPassword123"
    })

    token_a = login_a.json()["access_token"]
    headers_a = {"Authorization": f"Bearer {token_a}"}

    # User A creates an expense
    expense = client.post("/expenses/", headers=headers_a, json={
        "title": "Private Expense",
        "amount": 500,
        "category": "Food",
        "expense_date": "2026-12-04"
    })

    expense_id = expense.json()["id"]

    # Create User B
    client.post("/auth/register", json={
        "full_name": "User B",
        "email": "userb@example.com",
        "password": "TestPassword123"
    })

    login_b = client.post("/auth/login", data={
        "username": "userb@example.com",
        "password": "TestPassword123"
    })

    token_b = login_b.json()["access_token"]
    headers_b = {"Authorization": f"Bearer {token_b}"}

    response = client.get(
    "/expenses/",
    headers=headers_b
)

    assert response.status_code == 200

    expense_ids = [
    item["id"]
    for item in response.json()["items"]
]

    assert expense_id not in expense_ids


def test_user_cannot_update_or_delete_another_users_expense(client):
    # Create User A
    client.post("/auth/register", json={
        "full_name": "Owner User",
        "email": "owner@example.com",
        "password": "TestPassword123"
    })

    login_a = client.post("/auth/login", data={
        "username": "owner@example.com",
        "password": "TestPassword123"
    })

    headers_a = {
        "Authorization": f"Bearer {login_a.json()['access_token']}"
    }

    # User A creates an expense
    expense = client.post("/expenses/", headers=headers_a, json={
        "title": "Owner's Expense",
        "amount": 500,
        "category": "Food",
        "expense_date": "2026-12-04"
    })

    expense_id = expense.json()["id"]

    # Create User B
    client.post("/auth/register", json={
        "full_name": "Other User",
        "email": "other@example.com",
        "password": "TestPassword123"
    })

    login_b = client.post("/auth/login", data={
        "username": "other@example.com",
        "password": "TestPassword123"
    })

    headers_b = {
        "Authorization": f"Bearer {login_b.json()['access_token']}"
    }

    # User B tries to update User A's expense
    update_response = client.patch(
        f"/expenses/{expense_id}",
        headers=headers_b,
        json={"title": "Hacked Expense"}
    )

    assert update_response.status_code == 404

    # User B tries to delete User A's expense
    delete_response = client.delete(
        f"/expenses/{expense_id}",
        headers=headers_b
    )

    assert delete_response.status_code == 404


def test_expense_filtering_sorting_and_pagination(client):
    token = get_token(client)
    headers = {"Authorization": f"Bearer {token}"}

    # Create three expenses
    expenses = [
        {
            "title": "Coffee",
            "amount": 100,
            "category": "Food",
            "expense_date": "2026-12-01"
        },
        {
            "title": "Groceries",
            "amount": 500,
            "category": "Food",
            "expense_date": "2026-12-02"
        },
        {
            "title": "Laptop",
            "amount": 1000,
            "category": "Shopping",
            "expense_date": "2026-12-03"
        }
    ]

    for expense in expenses:
        response = client.post(
            "/expenses/",
            headers=headers,
            json=expense
        )
        assert response.status_code == 201

    # Test search by title
    response = client.get(
        "/expenses/?search=Coffee",
        headers=headers
    )
    assert response.status_code == 200
    assert response.json()["total"] == 1
    assert response.json()["items"][0]["title"] == "Coffee"

    # Test category filtering
    response = client.get(
        "/expenses/?category=Food",
        headers=headers
    )
    assert response.status_code == 200
    assert response.json()["total"] == 2

    # Test date range filtering
    response = client.get(
        "/expenses/?date_from=2026-12-01&date_to=2026-12-02",
        headers=headers
    )
    assert response.status_code == 200
    assert response.json()["total"] == 2

    # Test sorting by amount in descending order
    response = client.get(
        "/expenses/?sort_by=amount&sort_order=desc",
        headers=headers
    )
    assert response.status_code == 200
    amounts = [
        float(item["amount"])
        for item in response.json()["items"]
    ]
    assert amounts == [1000.0, 500.0, 100.0]

    # Test pagination
    response = client.get(
        "/expenses/?skip=1&limit=1",
        headers=headers
    )
    assert response.status_code == 200
    assert len(response.json()["items"]) == 1
    assert response.json()["total"] == 3


def test_invalid_expense_data(client):
    token = get_token(client)
    headers = {"Authorization": f"Bearer {token}"}

    # Negative amount should be rejected
    response = client.post(
        "/expenses/",
        headers=headers,
        json={
            "title": "Invalid Expense",
            "amount": -500,
            "category": "Food",
            "expense_date": "2026-12-04"
        }
    )

    assert response.status_code == 422

    # Missing required title should be rejected
    response = client.post(
        "/expenses/",
        headers=headers,
        json={
            "amount": 500,
            "category": "Food",
            "expense_date": "2026-12-04"
        }
    )

    assert response.status_code == 422


def test_invalid_expense_date_range(client):
    token = get_token(client)
    headers = {"Authorization": f"Bearer {token}"}

    response = client.get(
        "/expenses/?date_from=2026-12-10&date_to=2026-12-01",
        headers=headers
    )

    assert response.status_code == 422



def test_nonexistent_expense_id(client):
    token = get_token(client)
    headers = {"Authorization": f"Bearer {token}"}

    update_response = client.patch(
        "/expenses/999999",
        headers=headers,
        json={"title": "Updated Expense"}
    )

    assert update_response.status_code == 404

    delete_response = client.delete(
        "/expenses/999999",
        headers=headers
    )

    assert delete_response.status_code == 404
