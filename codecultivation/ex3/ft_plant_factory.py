class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")


if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    rose = Plant("Rose", 25.0, 30)
    print("Created: ", end="")
    rose.show()
    oak = Plant("Oak", 200.0, 365)
    print("Created: ", end="")
    oak.show()
    cac = Plant("Cactus", 5.0, 90)
    print("Created: ", end="")
    cac.show()
    sun = Plant("Sunflower", 80.0, 45)
    print("Created: ", end="")
    sun.show()
    fern = Plant("Fern", 15.0, 120)
    print("Created: ", end="")
    fern.show()
