from flask import Blueprint
from flask_jwt_extended import jwt_required

task_routes = Blueprint("task_routes", __name__)

@task_routes.route('/tasks', methods=['POST'])
@jwt_required()
def create_task_route():
    from app import create_task
    return create_task()


@task_routes.route('/get_all_tasks', methods=['GET'])
@jwt_required()
def get_all_tasks_route():
    from app import get_all_tasks
    return get_all_tasks()


@task_routes.route('/update_tasks/<int:task_id>', methods=['PUT'])
@jwt_required()
def update_task_route(task_id):
    from app import update_task
    return update_task(task_id)