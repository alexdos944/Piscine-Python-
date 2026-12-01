import random

PLAYERS = [
    "Alice", "bob", "Charlie", "dylan",
    "Emma", "Gregory", "john", "kevin", "Liam"
]


if __name__ == "__main__":
    print("=== Game Data Alchemist ===")
    print()
    print(f"Initial list of players: {PLAYERS}")
    capitalized = [name.capitalize() for name in PLAYERS]
    print(f"New list with all names capitalized: {capitalized}")
    iscap = [name for name in PLAYERS if name[0].isupper()]
    print(f"New list of capitalized names only: {iscap}")
    scores = {name: random.randint(0, 1000) for name in capitalized}
    print()
    print(f"Score dict: {scores}")
    total = sum(scores.values())
    moy = total / len(scores)
    print(f"Score average is {round(moy, 2)}")
    high = {name: scores[name] for name in scores if scores[name] > moy}
    print(f"High scores: {high}")
