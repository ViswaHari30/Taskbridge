from datetime import datetime
from config import db




class Task(db.Model):
    __table_args__ = {"schema": "task_schema"}
    __tablename__ = "tasks"

    task_id  = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text)
    status = db.Column(db.String(50), default="Not started")
    created_by = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow)

    def json(self):
        return {
            "task_id": self.task_id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "created_by": self.created_by,
            "created_at": (self.created_at.isoformat() if self.created_at else None),
            "updated_at": db.Column(db.DateTime, default=datetime.utcnow)

        }
