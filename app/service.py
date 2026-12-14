"""Business logic. Knows nothing about HTTP."""
from app.schemas import Todo


class TodoNotFound(Exception):
    pass


class TodoService:
    """Stores todos in memory, so data resets when the app restarts."""

    def __init__(self) -> None:
        self._todos: dict[int, Todo] = {}
        self._next_id = 1

    def list(self) -> list[Todo]:
        return list(self._todos.values())

    def create(self, title: str) -> Todo:
        title = title.strip()
        if not title:
            raise ValueError("Title cannot be blank")
        todo = Todo(id=self._next_id, title=title)
        self._todos[todo.id] = todo
        self._next_id += 1
        return todo

    def complete(self, todo_id: int) -> Todo:
        todo = self._get(todo_id)
        todo.done = True
        return todo

    def delete(self, todo_id: int) -> None:
        self._get(todo_id)
        del self._todos[todo_id]

    def _get(self, todo_id: int) -> Todo:
        if todo_id not in self._todos:
            raise TodoNotFound(todo_id)
        return self._todos[todo_id]
