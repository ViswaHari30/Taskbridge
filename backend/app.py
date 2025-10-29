from flask import Flask, logging, make_response, request, jsonify
from flask_jwt_extended import JWTManager, create_access_token, get_jwt_identity, jwt_required
from dotenv import load_dotenv
import os


load_dotenv()

from config import initialize_db, initialize_routes
from models.tasks import Task

app = Flask(__name__)

# Set JWT secret key
jwt_secret = os.getenv("JWT_SECRET_KEY")
if not jwt_secret:
    raise ValueError("JWT_SECRET_KEY is not set in .env file!")

app.config['JWT_SECRET_KEY'] = jwt_secret

jwt = JWTManager(app)

# Initialize database
db = initialize_db(app)

# Mock user data
mock_user = {
    "username": "hari",
    "password": "password123"
}

@app.route('/auth/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    if username == mock_user["username"] and password == mock_user["password"]:
        access_token = create_access_token(identity=username)
        return jsonify({"access_token": access_token}), 200
    else:
        return jsonify({"message": "Invalid credentials"}), 401

def create_task():
    user_id = get_jwt_identity()
    data = request.get_json()
    title = data.get("title")
    description = data.get("description")
    status = data.get("status")

    if not title:
        return jsonify({"message": "Title is required"}), 400

    task = Task(title=title, description=description, created_by=user_id, status=status)
    db.session.add(task)
    db.session.commit()

    return jsonify({
        "message": "Task created successfully",
        "task": {
            "id": task.task_id,
            "title": task.title,
            "description": task.description,
            "status": task.status,
            "created_by": task.created_by,
            "created_at": task.created_at.isoformat(),
            "updated_at": task.updated_at.isoformat()
        }
    }), 200
    
def get_all_tasks():
    try:
        tasks = Task.query.all()

        tasks_list = []
        for task in tasks:
            tasks_list.append({
                "task_id": getattr(task, "task_id"),
                "title": getattr(task, "title"),
                "description": getattr(task, "description"),
                "status": getattr(task, "status"),
                "created_by": getattr(task, "created_by"),
                "created_at": task.created_at.isoformat() if task.created_at else None,
                "updated_at": task.updated_at.isoformat() if task.updated_at else None
            })

        
        return jsonify({"tasks_list": tasks_list}), 200

    except Exception as e:
        logging.exception("Exception occurred in get_all_tasks :: %s", e)
        return make_response(
            jsonify({"message": "Error fetching tasks"}), 500
        )
def update_task(task_id):
    user_id = get_jwt_identity()
    data = request.get_json()
    
    # Find the task
    task = Task.query.filter_by(task_id=task_id).first()
    
    if not task:
        return jsonify({"message": "Task not found"}), 404
    
    # Update fields if provided
    if "title" in data:
        if not data["title"]:
            return jsonify({"message": "Title cannot be empty"}), 400
        task.title = data["title"]
    
    if "description" in data:
        task.description = data["description"]
    
    if "status" in data:
        task.status = data["status"]

    db.session.commit()
    
    return jsonify({
        "message": "Task updated successfully",
        "task": {
            "id": task.task_id,
            "title": task.title,
            "description": task.description,
            "status": task.status,
            "created_by": task.created_by,
            "created_at": task.created_at.isoformat(),
            "updated_at": task.updated_at.isoformat()
        }
    }), 200

initialize_routes(app)

if __name__ == '__main__':
    app.run(debug=True)