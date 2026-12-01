def validate_ingredients(ingredients: str) -> str:
    from .light_spellbook import light_spell_allowed_ingredients

    allowed = light_spell_allowed_ingredients()
    text = ingredients.lower()
    if any(word in text for word in allowed):
        return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
