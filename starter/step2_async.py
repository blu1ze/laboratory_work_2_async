"""Шаг 2а. Корутины: await в цикле по-прежнему выполняет задачи по очереди."""

import asyncio

from timer import print_time


# One task: while it waits, the event loop is free
async def work(n: int) -> None:
    print(f"start {n}")
    await asyncio.sleep(1)
    print(f"done {n}")


# Each await finishes before the next coroutine is created
async def main() -> None:
    for n in range(1, 11):
        await work(n)


if __name__ == "__main__":
    with print_time():
        asyncio.run(main())
