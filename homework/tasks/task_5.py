import asyncio
from typing import Coroutine


async def limit_execution_time(
        coro: Coroutine,
        max_execution_time: float
) -> None:
    """Выполняет одну корутину с таймаутом
    Args:
        coro: корутина
        max_execution_time: int, максимально допустимое время
    """
    await asyncio.wait_for(coro, timeout=max_execution_time)


async def limit_execution_time_many(
        *coros: Coroutine,
        max_execution_time: float
) -> None:
    """Выполняет несколько корутин с таймаутом"""
    tasks = [asyncio.create_task(coro) for coro in coros]
    done, pending = await asyncio.wait(tasks, timeout=max_execution_time)
    for task in pending:
        task.cancel()

if __name__ == '__main__':
    async def checker_function():
        await asyncio.sleep(2)
    try:
        asyncio.run(limit_execution_time(checker_function(), 1))
    except asyncio.TimeoutError:
        print("Test✅")
