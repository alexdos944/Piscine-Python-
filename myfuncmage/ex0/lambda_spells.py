def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return sorted(artifacts, key=lambda a: a["power"], reverse=True)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda b: b["power"] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda c: f"* {c} *", spells))


def mage_stats(mages: list[dict]) -> dict:
    return {
        "max_power": max(mages, key=lambda m: m["power"])["power"],
        "min_power": min(mages, key=lambda n: n["power"])["power"],
        "avg_power": round(sum(map(lambda s: s["power"], mages))
                           / len(mages), 2)
    }


if __name__ == "__main__":
    artifacts = [
        {'name': 'Fire Staff', 'power': 92, 'type': 'fire'},
        {'name': 'Crystal Orb', 'power': 85, 'type': 'water'}
    ]
    result = artifact_sorter(artifacts)
    print("Testing artifact sorter...")
    print(f"{result[0]['name']} ({result[0]['power']} power)"
          f" comes before {result[1]['name']} ({result[1]['power']} power)")
    mages = [
        {'name': 'aaa', 'power': 90, 'element': 'fire'},
        {'name': 'bbb', 'power': 54, 'element': 'wind'},
        {'name': 'ccc', 'power': 40, 'element': 'water'}
    ]
    resultpower = power_filter(mages, 50)
    print("Testing power filter...")
    for mage in resultpower:
        print(f"{mage['name']} has : {mage['power']}")
    print("Testing spell transformer...")
    spells = [
        "fireball", "heal", "shield"
    ]
    resultspell = spell_transformer(spells)
    print(" ".join(resultspell))
    statsresult = mage_stats(mages)
    print(statsresult)
