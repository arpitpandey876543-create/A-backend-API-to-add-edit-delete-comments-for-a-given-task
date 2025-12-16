import json
from app import app, db


def setup_function():
    with app.app_context():
        db.drop_all()
        db.create_all()


def test_add_comment():
    client = app.test_client()

    response = client.post(
        "/comments",
        data=json.dumps({
            "content": "This is a test comment"
        }),
        content_type="application/json"
    )
