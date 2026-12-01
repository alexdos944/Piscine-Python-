import typing
import random

PLAYERS = [
    "bob", "alice", "dylan", "charlie"
]


ACTIONS = [
    "climb", "move", "run", "grab", "eat", "sleep", "swim", "use", "release"
]


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    while True:
        yield (random.choice(PLAYERS), random.choice(ACTIONS))


def consume_event(
        events: list[tuple[str, str]]
) -> typing.Generator[tuple[str, str], None, None]:
    while len(events) > 0:
        ev = random.choice(events)
        events.remove(ev)
        yield ev


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===")
    gen = gen_event()
    for i in range(1000):
        name, action = next(gen)
        print(f"Event {i}: Player {name} did action {action}")
    events: list[tuple[str, str]] = []
    for _ in range(10):
        events.append(next(gen))
    print(f"Built list of 10 events: {events}")
    for ev in consume_event(events):
        print(f"Got event from list: {ev}")
        print(f"Remains in list: {events}")
