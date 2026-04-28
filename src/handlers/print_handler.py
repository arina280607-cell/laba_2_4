import asyncio
from src.contracts.tasks import Task
from src.logger import log

class PrintHandler:
    name = "print"
    async def handle(self, task: Task) -> None:
        await asyncio.sleep(1) # имитация работы
        log(f"выполнена задача: {task}")