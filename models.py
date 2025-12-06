from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200))

    comments = db.relationship("Comment", backref="task", cascade="all, delete")

class Comment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    text = db.Column(db.String(500))
    
    task_id = db.Column(db.Integer, db.ForeignKey("task.id"))
