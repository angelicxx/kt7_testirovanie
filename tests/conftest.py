import pytest
from app import create_app
from app.repositories import SQLiteTaskRepository
from app.services import TaskService

@pytest.fixture
def repo(tmp_path):
    db_path = tmp_path / "tasks.db"
    repo = SQLiteTaskRepository(database_path=str(db_path))
    repo.init_db()
    return repo

@pytest.fixture
def service_with_stub_repo():
    # Service with stub repository for hybrid negative scenarios
    class StubRepo:
        def add_task(self, title):
            if not title or not title.strip():
                raise ValueError("Invalid title")
            return type("T", (), {"id": 1, "title": title, "done": False})
        def list_tasks(self):
            return [type("T", (), {"id": 1, "title": "Stub Task", "done": False})]
        def toggle_done(self, task_id):
            return None  # simulate failure
        def delete_task(self, task_id):
            return False

    from app.services import TaskService
    return TaskService(StubRepo())

@pytest.fixture
def client_full_stack(tmp_path):
    db_path = str(tmp_path / "full.db")
    app = create_app(database_path=db_path)
    app.testing = True
    with app.test_client() as client:
        yield client
