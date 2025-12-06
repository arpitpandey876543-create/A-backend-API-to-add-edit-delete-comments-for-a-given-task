from flask import Blueprint, request, jsonify
from models import db, Comment, Task

routes = Blueprint("routes", __name__)

# Add comment
@routes.route("/tasks/<int:id>/comments", methods=["POST"])
def add_comment(id):
    text = request.json.get("text")
    comment = Comment(text=text, task_id=id)
    db.session.add(comment)
    db.session.commit()
    return jsonify({"message": "Comment added"})


# Edit comment
@routes.route("/comments/<int:id>", methods=["PUT"])
def update_comment(id):
    text = request.json.get("text")
    comment = Comment.query.get(id)
    comment.text = text
    db.session.commit()
    return jsonify({"message": "Comment updated"})


# Delete comment
@routes.route("/comments/<int:id>", methods=["DELETE"])
def delete_comment(id):
    comment = Comment.query.get(id)
    db.session.delete(comment)
    db.session.commit()
    return jsonify({"message": "Comment deleted"})


# Get comments for task
@routes.route("/tasks/<int:id>/comments", methods=["GET"])
def get_comments(id):
    data = Comment.query.filter_by(task_id=id).all()
    result = [{"id": c.id, "text": c.text} for c in data]
    return jsonify(result)
