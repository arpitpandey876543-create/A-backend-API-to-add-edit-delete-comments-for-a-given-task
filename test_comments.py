import json
from app import app, db

def setup_function():
    with app.app_context():
        db.drop_all()
        db.create_all()


def test_add_comment():
    client = app.test_client()

    client.post("/tasks/1/comments", json={"text": "Hello"})

    res = client.get("/tasks/1/comments")
    data = res.get_json()

    assert len(data) == 1
    assert data[0]["text"] == "Hello"


def test_edit_comment():
    client = app.test_client()

    client.post("/tasks/1/comments", json={"text": "old"})

    client.put("/comments/1", json={"text": "new"})

    res = client.get("/tasks/1/comments")
    assert res.get_json()[0]["text"] == "new"


def test_delete_comment():
    client = app.test_client()

    client.post("/tasks/1/comments", json={"text": "remove"})
    client.delete("/comments/1")

    res = client.get("/tasks/1/comments")
    assert res.get_json() == []
