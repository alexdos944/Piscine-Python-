class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        self._height = height
        self._age = age

    def show(self) -> None:
        print(f"{self._name}: {self._height}cm, {self._age} days old")


class Flower(Plant):
    def __init__(
            self, name: str, height: float, age: int, color: str
            ) -> None:
        super().__init__(name, height, age)
        self._color = color
        self._bloomed = False

    def bloom(self) -> None:
        print(f"{self._name} has not bloomed yet")
        print(f"[asking the {self._name.lower()} to bloom]")
        self._bloomed = True
        self.show()
        print(f"{self._name} is blooming beautifully!")

    def show(self) -> None:
        super().show()
        print(f"Color: {self._color}")


class Tree(Plant):
    def __init__(
            self, name: str, height: float, age: int, diameter: float
            ) -> None:
        super().__init__(name, height, age)
        self._diameter = diameter

    def produce_shade(self) -> None:
        message = (
                f"Tree {self._name} now produces a shade of "
                f"{self._height}cm long and {self._diameter}cm wide."
                    )
        print(f"[asking the {self._name.lower()} to produce shade]")
        print(message)

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self._diameter}cm")


class Vegetable(Plant):
    def __init__(
            self, name: str, height: float, age: int, season: str, nutri: float
            ) -> None:
        super().__init__(name, height, age)
        self._season = season
        self._nutri = nutri

    def age(self) -> None:
        self._age = self._age + 1
        self._nutri = self._nutri + 1

    def grow(self) -> None:
        self._height = round(self._height + 2.1, 1)

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self._season}")
        print(f"Nutritional value: {self._nutri}")


if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    rose.bloom()
    print("")
    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    oak.produce_shade()
    print("")
    print("=== Vegetable")
    tomato = Vegetable("Tomato", 5.0, 10, "April", 0)
    tomato.show()
    nb = 20
    print(f"[make {tomato._name.lower()} grow and age for {nb} days]")
    for _ in range(nb):
        tomato.grow()
        tomato.age()
    tomato.show()
