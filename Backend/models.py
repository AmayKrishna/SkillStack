from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Skill(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    platform = db.Column(db.String(100), nullable=False)
    resource_type = db.Column(db.String(100), nullable=False)
    status = db.Column(db.String(20), default='started')  # started, in-progress, completed
    hours = db.Column(db.Integer, default=0)
    notes = db.Column(db.Text, default="")
    difficulty = db.Column(db.String(20), default="medium")  # easy, medium, hard
    date_added = db.Column(db.DateTime, default=datetime.utcnow)  
