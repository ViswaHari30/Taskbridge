from flask_sqlalchemy import SQLAlchemy
from flask import Flask
import os
from dotenv import load_dotenv

load_dotenv()


db = SQLAlchemy()

def initialize_db(app):
    db_connection_string = os.getenv("DB_URL")
    
    if not db_connection_string:
        raise ValueError("DATABASE_URL environment variable is not set!")
    
    app.config["SQLALCHEMY_DATABASE_URI"] = db_connection_string
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    
    db.init_app(app)
    
    with app.app_context():
        db.create_all()
    
    return db

def initialize_routes(app):
    
    from routes.tasks_route import task_routes
    app.register_blueprint(task_routes)
    