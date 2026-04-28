import asyncio
from typing import Iterable
from src.contracts.handler import TaskHandler
from src.contracts.tasks import Task
from src.logger import log

class AsyncExecutor:
    """
    Асинхронный исполнитель задач с поддержкой контекстного менеджера
    """
    def __init__(self, handlers: Iterable[TaskHandler], workers: int = 3):
        self.handlers = list(handlers)
        self.workers_count = workers
        self.queue = asyncio.Queue()

    async def load_tasks(self, tasks: Iterable[Task]) -> None:
        """Загрузка задач в асинхронную очередь"""
        for task in tasks:
            await self.queue.put(task)

    async def _worker(self):
        """Воркер, который обрабатывает задачи параллельно"""
        while not self.queue.empty():
            task = await self.queue.get()
            for handler in self.handlers:
                try:
                    await handler.handle(task)
                except Exception as error:
                    log(f"Ошибка в {handler.name}: {error}")
            self.queue.task_done()

    async def run(self) -> None:
        """Запуск пула воркеров"""
        workers = [asyncio.create_task(self._worker()) for _ in range(self.workers_count)]
        await asyncio.gather(*workers)

    async def __aenter__(self):
        log("Исполнитель запущен")
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        log("Исполнитель завершил работу")