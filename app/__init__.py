from flask import Flask
from .controllers import create_tasks_blueprint
from .services import TaskService
from .repositories import SQLiteTaskRepository

def create_app(repo=None, service=None, database_path=":memory:"):
    app = Flask(__name__)
    # Dependency wiring with simple defaults
    if repo is None:
        repo = SQLiteTaskRepository(database_path=database_path)
        repo.init_db()
    if service is None:
        service = TaskService(repo)

    tasks_bp = create_tasks_blueprint(service)
    app.register_blueprint(tasks_bp, url_prefix="/")
    return app
