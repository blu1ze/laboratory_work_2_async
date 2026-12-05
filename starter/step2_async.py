"""Шаг 2б. Корутины через asyncio.gather: все 10 задач ждут одновременно."""

import asyncio

from timer import print_time


# One task: while it waits, the event loop is free
async def work(n: int) -> None:
    print(f"start {n}")
    await asyncio.sleep(1)
    print(f"done {n}")


# Start all coroutines together and wait for all of them
async def main() -> None:
    coroutines = [work(n) for n in range(1, 11)]
    await asyncio.gather(*coroutines)


if __name__ == "__main__":
    with print_time():
        asyncio.run(main())
