import asyncio


async def coroutines_execution_order(i: int = 42) -> int:
    """Выполняет операции над числом, возвращает код,
    соответствующий порядку операций. 1 - первая операция 2 - вторая
    Args:
        i: стартовое число
    Returns:
        число состоящее из 1 и 2
    """
    result = []

    async def task_1(i: int):
        result.append('1')
        if i == 0:
            return

        if i > 5:
            await task_2(i // 2)
        else:
            await task_2(i - 1)

    async def task_2(i: int):
        result.append('2')
        if i == 0:
            return

        if i % 2 == 0:
            await task_1(i // 2)
        else:
            await task_2(i - 1)

    await task_1(i)
    return int(''.join(result))

if __name__ == '__main__':
    assert asyncio.run(coroutines_execution_order(42)) == 122122122
    print("Test✅")
