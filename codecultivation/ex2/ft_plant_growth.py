class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def grow(self) -> None:
        self.height = round(self.height + 0.8, 1)

    def age_up(self) -> None:
        self.age = self.age + 1

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")


if __name__ == "__main__":
    print("=== Garden Plant Growth ===")
    rose = Plant("Rose", 25, 30)
    rose.show()

    first_height = rose.height

    for day in range(1, 8):
        print(f"=== Day {day} ===")
        rose.age_up()
        rose.grow()
        rose.show()

    croissance = round(rose.height - first_height, 1)
    print(f"Growth this week: {croissance}cm")
