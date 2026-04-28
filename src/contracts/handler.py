from typing import Protocol, runtime_checkable
from src.contracts.tasks import Task

@runtime_checkable
class TaskHandler(Protocol):
    """
    контракт обработчика задач
    """
    name: str
    async def handle(self, task: Task) -> None: ...