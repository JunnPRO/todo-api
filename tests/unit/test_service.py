import pytest

from app.service import TodoNotFound, TodoService


def test_create_trims_title_and_assigns_ids():
    service = TodoService()
    first = service.create("  Study  ")
    second = service.create("Sleep")
    assert (first.id, first.title, first.done) == (1, "Study", False)
    assert second.id == 2


def test_blank_title_is_rejected():
    with pytest.raises(ValueError):
        TodoService().create("   ")


def test_complete_marks_done():
    service = TodoService()
    todo = service.create("Study")
    assert service.complete(todo.id).done is True


def test_delete_removes_todo():
    service = TodoService()
    todo = service.create("Study")
    service.delete(todo.id)
    assert service.list() == []


@pytest.mark.parametrize("action", ["complete", "delete"])
def test_unknown_id_raises(action):
    with pytest.raises(TodoNotFound):
        getattr(TodoService(), action)(99)
