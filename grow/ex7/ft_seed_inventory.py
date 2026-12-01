def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    if unit == "packets":
        print(seed_type, "seeds:  ", quantity, "packets available")
    if unit == "packets":
        print(seed_type, "seeds:  ", quantity, "grams total")
    if unit == "packets":
        print(seed_type, "seeds:  ", "covers", quantity, "square meters")
    else:
        print("Unknown unit type")
