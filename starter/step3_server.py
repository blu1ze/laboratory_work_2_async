"""Шаг 3а. Синхронный сервер: клиенты обслуживаются по очереди."""

import time

from timer import log, print_time

# (клиент, сколько секунд база отвечает на его запрос)
CLIENTS = [
    ("alice", 0.5),
    ("bob", 5.0),
    ("carol", 0.5),
    ("dave", 0.5),
    ("eve", 0.5),
]


# Handle one request: time.sleep stands for a blocking database call
def handle_request(client: str, duration: float) -> None:
    log(f"{client}: запрос принят")
    time.sleep(duration)
    log(f"{client}: ответ отправлен")


# Serve the clients one after another
def main() -> None:
    for client, duration in CLIENTS:
        handle_request(client, duration)


if __name__ == "__main__":
    with print_time():
        main()
