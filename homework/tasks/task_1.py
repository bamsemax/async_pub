import asyncio
from asyncio import Task
from typing import Callable, Coroutine, Any


async def await_my_func(f: Callable[..., Coroutine] | Task | Coroutine) -> Any:
    """Функция принимает на вход одну из стадий жизненного цикла корутины
    и возвращает результат выполнения.
    """
    if isinstance(f, Callable):
        coro = f()
        return await coro
    elif isinstance(f, Task):
        return await f
    elif isinstance(f, Coroutine):
        return await f
    else:
        raise ValueError('invalid argument')


if __name__ == '__main__':
    async def simple_fun():
        return True

    async def checker():
        result = await await_my_func(simple_fun)
        assert result is True
        result = await await_my_func(simple_fun())
        assert result is True
        t = asyncio.create_task(simple_fun())
        result = await await_my_func(t)
        assert result is True

    asyncio.run(checker())
    print("Test✅")
