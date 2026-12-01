import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        pos = input("Enter new coordinates as floats in format 'x,y,z': ")
        parts = pos.split(",")
        if len(parts) != 3:
            print("Invalid syntax")
            continue
        try:
            values: list[float] = []
            for part in parts:
                values.append(float(part))
        except ValueError as e:
            print(f"Error on parameter '{part}': {e}")
            continue
        return (values[0], values[1], values[2])


if __name__ == "__main__":
    print("=== Game Coordinate System ===")
    print("")
    print("Get a first set of coordinates")
    pos = get_player_pos()
    print(f"Got a first tuple: {pos}")
    x = pos[0]
    y = pos[1]
    z = pos[2]
    print(f"It includes: X={x}, Y={y}, Z={z}")
    print(
            f"Distance to center: "
            f"{round(math.sqrt(x**2 + y**2 + z**2), 4)}"
          )
    print("")
    print("Get a second set of coordinates")
    pos2 = get_player_pos()
    x2, y2, z2 = pos2
    print(f"Distance between the 2 sets of coordinates: "
          f"{round(math.sqrt((x2 - x)**2 + (y2 - y)**2 + (z2 - z)**2), 4)}")
