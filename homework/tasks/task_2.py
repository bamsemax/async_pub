async def magic_func() -> int:
    """Функция возвращает ответ на главный вопрос жизни, вселенной и вообще"""
    return 42


async def fix_this_code() -> int:
    """Функция возвращает результат работы magic_func"""
    return await magic_func()

if __name__ == '__main__':
    import asyncio
    result = asyncio.run(fix_this_code())
    assert result == 42
    print("Test✅")
