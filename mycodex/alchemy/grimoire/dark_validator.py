from .dark_spellbook import dark_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    allowed = dark_spell_allowed_ingredients()
    text = ingredients.lower()
    if any(word in text for word in allowed):
        return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
