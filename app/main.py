@app.get("/users/{user_id}")
def get_user(user_id: int):
    if user_id == 1:
        return {
            "id": 1,
            "name": "Isma"
        }

    elif user_id == 2:
        return {
            "id": 2,
            "name": "Rahul"
        }

    return {
        "error": "User not found"
    }