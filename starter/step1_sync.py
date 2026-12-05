"""Шаг 1. Синхронная программа: 10 задач выполняются строго по очереди."""

import time

from timer import print_time


# One task: wait for a second, blocking the whole program
def work(n: int) -> None:
    print(f"start {n}")
    time.sleep(1)
    print(f"done {n}")


# Run the tasks one after another
def main() -> None:
    for n in range(1, 11):
        work(n)


if __name__ == "__main__":
    with print_time():
        main()
