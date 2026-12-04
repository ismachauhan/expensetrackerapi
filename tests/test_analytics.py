def test_unauthorized_analytics_access(client):
    response = client.get("/analytics/")
    assert response.status_code == 401



def test_expense_analytics(client):
    # Register and log in
    client.post("/auth/register", json={
        "full_name": "Analytics Tester",
        "email": "analytics@example.com",
        "password": "TestPassword123"
    })

    login = client.post("/auth/login", data={
        "username": "analytics@example.com",
        "password": "TestPassword123"
    })

    token = login.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Create two expenses
    expenses = [
        {
            "title": "Groceries",
            "amount": 500,
            "category": "Food",
            "expense_date": "2026-12-04"
        },
        {
            "title": "Bus Ticket",
            "amount": 200,
            "category": "Travel",
            "expense_date": "2026-12-04"
        }
    ]

    for expense in expenses:
        response = client.post(
            "/expenses/",
            headers=headers,
            json=expense
        )
        assert response.status_code == 201

    # Fetch analytics
    response = client.get("/analytics/", headers=headers)

    assert response.status_code == 200

    data = response.json()

    assert data["total_expenses"] == 2
    assert float(data["total_spending"]) == 700.0
    assert float(data["average_expense"]) == 350.0
    assert float(data["highest_expense"]) == 500.0
    assert len(data["category_breakdown"]) == 2
    assert len(data["monthly_spending"]) == 1
