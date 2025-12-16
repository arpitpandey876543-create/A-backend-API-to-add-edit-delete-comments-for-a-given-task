from flask import Blueprint, request, jsonify
from models import db, Comment

# ✅ Blueprint (NO app import here)
routes = Blueprint("routes", __name__)

@routes.route("/", methods=["GET"])
def home():
    return "Flask app is running!"

@routes.route("/comments", methods=["POST"])
def add_comment():
    data = request.get_json()
    comment = Comment(content=data["content"])
    db.session.add(comment)
    db.session.commit()
    return jsonify({"id": comment.id, "content": comment.content}), 201

@routes.route("/comments", methods=["GET"])
def get_comments():
    comments = Comment.query.all()
    return jsonify([
        {"id": c.id, "content": c.content} for c in comments
    ])


