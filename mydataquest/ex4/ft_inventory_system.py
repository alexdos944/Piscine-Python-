import sys


def main() -> None:
    print("=== Inventory System Analysis ===")
    inventory: dict[str, int] = {}
    for arg in sys.argv[1:]:
        parts = arg.split(":")
        if len(parts) != 2:
            print(f"Error - invalid parameter '{arg}'")
            continue
        name = parts[0]
        if name in inventory:
            print(f"Redundant item '{name}' - discarding")
            continue
        try:
            inventory[name] = int(parts[1])
        except ValueError as e:
            print(f"Quantity error for '{name}': {e}")
    print(f"Got inventory: {inventory}")
    item_list = list(inventory.keys())
    print(f"Item list: {item_list}")
    total = sum(inventory.values())
    print(f"Total quantity of the {len(inventory)} items: {total}")
    try:
        for name in inventory.keys():
            purcent = round(inventory[name] / total * 100, 1)
            print(f"Item {name} represents {purcent}%")
    except ZeroDivisionError:
        print("Cannot compute percentages: total quantity is 0")
    if not inventory:
        print("No valid items in the inventory.")
        return
    most = item_list[0]
    for item in item_list:
        if inventory[item] > inventory[most]:
            most = item
    print(f"Item most abundant: {most} with quantity {inventory[most]}")
    least = item_list[0]
    for item in item_list:
        if inventory[item] < inventory[least]:
            least = item
    print(f"Item least abundant: {least} with quantity {inventory[least]}")
    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
