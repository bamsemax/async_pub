import asyncio
from dataclasses import dataclass
from typing import Awaitable


@dataclass
class Ticket:
    number: int
    key: str


async def coroutines_execution_order(coros: list[Awaitable[Ticket]]) -> str:
    """Принимает на вход список корутин, возвращающих объекты типа Ticket
    Сортирует результаты их выполнения по полю number и
    возвращает строку, состоящую из подряд записанных полей key
    Args:
        coros: list[Awaitable[Ticket]], список корутин
    Returns:
        строка, содержащая подряд записанные поля key
    """
    task_list = []
    for cor in coros:
        t = asyncio.create_task(cor)
        task_list.append(t)

    ticket_data = await asyncio.gather(*task_list)
    ticket_data.sort(key=lambda x: x.number)
    return ''.join(ticket.key for ticket in ticket_data)

if __name__ == '__main__':
    async def first_ex():
        example = Ticket(number=1, key='Happy')
        return example

    async def second_ex():
        example = Ticket(number=3, key='Year')
        return example

    async def third_ex():
        example = Ticket(number=2, key='New')
        return example

    result = asyncio.run(coroutines_execution_order(
        [first_ex(), second_ex(), third_ex()])
    )
    assert result == 'HappyNewYear'
    print("Test✅")
