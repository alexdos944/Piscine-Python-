from ex0 import CreatureFactory, FlameFactory, AquaFactory
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex2 import (
    InvalidStrategy, BattleStrategy,
    NormalStrategy, AggressiveStrategy, DefensiveStrategy
)


def tournoi(
        opponents: list[tuple[CreatureFactory, BattleStrategy]]
        ) -> None:
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")
    try:
        for i in range(len(opponents)):
            for j in range(i + 1, len(opponents)):
                factory1, strat1 = opponents[i]
                factory2, strat2 = opponents[j]
                c1 = factory1.create_base()
                c2 = factory2.create_base()
                print()
                print("* Battle *")
                print(c1.describe())
                print("vs.")
                print(c2.describe())
                print("now fight!")
                strat1.act(c1)
                strat2.act(c2)
    except InvalidStrategy as e:
        print(f"Battle error, aborting tournament: {e}")


if __name__ == "__main__":
    print("Tournament 0 (basic)")
    print("[ (Flameling+Normal), (Healing+Defensive) ]")
    tournoi([
        (FlameFactory(), NormalStrategy()),
        (HealingCreatureFactory(), DefensiveStrategy())
    ])
    print()
    print("Tournament 1 (error)")
    print("[ (Flameling+Aggressive), (Healing+Defensive) ]")
    tournoi([
        (FlameFactory(), AggressiveStrategy()),
        (HealingCreatureFactory(), DefensiveStrategy()),
    ])
    print()
    print("Tournament 2 (multiple)")
    print("[ (Aquabub+Normal), (Healing+Defensive), (Transform+Aggressive) ]")
    tournoi([
        (AquaFactory(), NormalStrategy()),
        (HealingCreatureFactory(), DefensiveStrategy()),
        (TransformCreatureFactory(), AggressiveStrategy())
    ])
