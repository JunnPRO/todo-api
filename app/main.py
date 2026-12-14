"""HTTP layer."""
from fastapi import FastAPI, HTTPException, Response

from app.config import get_settings
from app.schemas import Todo, TodoCreate
from app.service import TodoNotFound, TodoService


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(title=settings.app_name)
    service = TodoService()

    @app.get("/health")
    def health():
        return {"status": "ok", "version": settings.version}

    @app.get("/todos", response_model=list[Todo])
    def list_todos():
        return service.list()

    @app.post("/todos", response_model=Todo, status_code=201)
    def create_todo(body: TodoCreate):
        try:
            return service.create(body.title)
        except ValueError as error:
            raise HTTPException(422, str(error))

    @app.patch("/todos/{todo_id}/done", response_model=Todo)
    def complete_todo(todo_id: int):
        try:
            return service.complete(todo_id)
        except TodoNotFound:
            raise HTTPException(404, "Todo not found")

    @app.delete("/todos/{todo_id}", status_code=204)
    def delete_todo(todo_id: int):
        try:
            service.delete(todo_id)
        except TodoNotFound:
            raise HTTPException(404, "Todo not found")
        return Response(status_code=204)

    return app


app = create_app()
