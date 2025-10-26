import pytest

# Hybrid integration tests: mix of top-down and bottom-up strategies

def test_full_stack_positive_flow(client_full_stack):
    # Add and list tasks (full stack integration)
    r = client_full_stack.post("/tasks", json={"title": "Hybrid test"})
    assert r.status_code == 201
    r = client_full_stack.get("/tasks")
    tasks = r.get_json()
    assert any(t["title"] == "Hybrid test" for t in tasks)

def test_service_with_stub_negative_flow(service_with_stub_repo):
    # Test hybrid case where repo is stubbed
    # Positive add
    t = service_with_stub_repo.add_task("Stub valid")
    assert t.title == "Stub valid"
    # Negative toggle (stub returns None)
    res = service_with_stub_repo.toggle_done(99)
    assert res is None
    # Negative delete (returns False)
    deleted = service_with_stub_repo.delete_task(1)
    assert deleted is False

def test_error_handling_in_controller(client_full_stack):
    # Negative case: empty title should trigger 400 from controller
    r = client_full_stack.post("/tasks", json={"title": "   "})
    assert r.status_code == 400
    assert "error" in r.get_json()

def test_integration_toggle_and_delete(client_full_stack):
    # Add new task, toggle, then delete
    r = client_full_stack.post("/tasks", json={"title": "Test toggle"})
    assert r.status_code == 201
    task_id = r.get_json()["id"]
    # Toggle
    r = client_full_stack.patch(f"/tasks/{task_id}")
    assert r.status_code == 200
    assert r.get_json()["done"] is True
    # Delete
    r = client_full_stack.delete(f"/tasks/{task_id}")
    assert r.status_code == 200
