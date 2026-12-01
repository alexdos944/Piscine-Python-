class Plant:
    class Stats:
        def __init__(self) -> None:
            self._grow_count = 0
            self._age_count = 0
            self._show_count = 0

        def add_grow(self) -> None:
            self._grow_count += 1

        def add_age(self) -> None:
            self._age_count += 1

        def add_show(self) -> None:
            self._show_count += 1

        def display(self) -> None:
            print(
                f"Stats: {self._grow_count} grow, "
                f"{self._age_count} age, {self._show_count} show"
                )

    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        self._height = height
        self._age = age
        self._stats = Plant.Stats()

    def display_stats(self) -> None:
        print(f"[statistics for {self._name}]")
        self._stats.display()

    def grow(self) -> None:
        self._stats.add_grow()
        self._height = round(self._height + 0.8, 1)

    def age_up(self) -> None:
        self._stats.add_age()
        self._age = self._age + 1

    def show(self) -> None:
        self._stats.add_show()
        print(f"{self._name}: {self._height}cm, {self._age} days old")

    @staticmethod
    def is_older(age: int) -> bool:
        return age > 365

    @classmethod
    def create_anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)


class Flower(Plant):
    def __init__(
            self, name: str, height: float, age: int, color: str
            ) -> None:
        super().__init__(name, height, age)
        self._color = color
        self._bloomed = False

    def grow(self) -> None:
        self._stats.add_grow()
        self._height = self._height + 8

    def bloom(self) -> None:
        print(f"[asking the {self._name.lower()} to grow and bloom]")
        self._bloomed = True
        self.grow()

    def show(self) -> None:
        super().show()
        print(f"Color: {self._color}")
        if self._bloomed:
            print(f"{self._name} is blooming beautifully!")
        else:
            print(f"{self._name} has not bloomed yet")


class Tree(Plant):
    class TreeStats(Plant.Stats):
        def __init__(self) -> None:
            super().__init__()
            self._shade_count = 0

        def add_shade(self) -> None:
            self._shade_count += 1

        def display(self) -> None:
            super().display()
            print(f"{self._shade_count} shade")

    def __init__(
            self, name: str, height: float, age: int, diameter: float
            ) -> None:
        super().__init__(name, height, age)
        self._diameter = diameter
        self._stats: "Tree.TreeStats" = Tree.TreeStats()
        self._shade = False

    def produce_shade(self) -> None:
        self._stats.add_shade()
        print(f"[asking the {self._name.lower()} to produce shade]")
        print(
            f"Tree {self._name} now produces a shade of "
            f"{self._height}cm long and {self._diameter}cm wide."
            )

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self._diameter}cm")


class Seed(Flower):
    def __init__(
            self, name: str, height: float, age: int, color: str, seeds: int
            ) -> None:
        super().__init__(name, height, age, color)
        self._seeds = seeds

    def grow(self) -> None:
        self._stats.add_grow()
        self._height = self._height + 30

    def age_up(self) -> None:
        self._stats.add_age()
        self._age = self._age + 20

    def bloom(self) -> None:
        print(f"[make {self._name.lower()} grow, age and bloom]")
        self._bloomed = True
        self.grow()
        self.age_up()
        self._seeds = self._seeds + 42

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self._seeds}")


def show_plant_stats(plant: Plant) -> None:
    plant.display_stats()


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.is_older(30)}")
    print(f"Is 400 days more than a year? -> {Plant.is_older(400)}")
    print("")
    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    show_plant_stats(rose)
    rose.bloom()
    rose.show()
    show_plant_stats(rose)
    print("")
    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    show_plant_stats(oak)
    oak.produce_shade()
    show_plant_stats(oak)
    print("")
    print("=== Seed")
    sun = Seed("Sunflower", 80.0, 45, "yellow", 0)
    sun.show()
    sun.bloom()
    sun.show()
    show_plant_stats(sun)
    print("")
    print("=== Anonymous")
    mystere = Plant.create_anonymous()
    mystere.show()
    show_plant_stats(mystere)
