import asyncio
from src.contracts.tasks import Task
from src.logger import log

class SaveHandler:
    name = "save"
    async def handle(self, task: Task) -> None:
        await asyncio.sleep(2) # имитация сохранения в БД
        log(f"задача {task.id} сохранена")