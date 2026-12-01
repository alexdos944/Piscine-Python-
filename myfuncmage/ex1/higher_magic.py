from collections.abc import Callable


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def combined(target: str, power: int) -> tuple:
        return (spell1(target, power), spell2(target, power))
    return combined


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def amplified(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)
    return amplified


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def casted(target: str, power: int) -> str:
        if condition(target, power):
            return spell(target, power)
        return "Spell fizzled"
    return casted


def spell_sequence(spells: list[Callable]) -> Callable:
    def sequence(target: str, power: int) -> list[str]:
        results = []
        for spell in spells:
            results.append(spell(target, power))
        return results
    return sequence


if __name__ == "__main__":
    def fireball(target: str, power: int) -> str:
        return f"Fireball hits {target} for {power}"

    def heal(target: str, power: int) -> str:
        return f"Heals {target} for {power} HP"

    combined = spell_combiner(fireball, heal)
    print("Testing spell combiner...")
    print(f"Combined spell result: {', '.join(combined('Dragon', 10))}")
    print()
    amplified = power_amplifier(fireball, 20)
    print("Testing power amplifier...")
    print(f"Original: {fireball('Dragon', 10)}")
    print(f"Amplified:  {amplified('Dragon', 10)}")
    print()
    cast = conditional_caster(lambda target, power: power >= 50, fireball)
    print("Testing conditional caster...")
    print(cast('dragon', 40))
    print(cast('dragon', 60))
    print()
    seq = spell_sequence([fireball, heal])
    print("Testing sequence...")
    for result in seq('Dragon', 10):
        print(result)
