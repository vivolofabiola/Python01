#!/usr/bin/env python3
class Plant:
    def __init__(
            self,
            name: str,
            height: float,
            days_old: int,
            grow_rate: float
            ) -> None:
        self.name = name
        self.height = height
        self.days_old = days_old
        self.grow_rate = grow_rate

    def grow(self) -> None:
        self.height += self.grow_rate

    def age(self) -> None:
        self.days_old += 1

    def show(self) -> None:
        height = round(self.height, 1)
        print(f"{self.name}: {height}cm, {self.days_old} days old")


if __name__ == "__main__":

    rose = Plant("Rose", 20, 10, 0.5)
    tulip = Plant("Tulip", 25, 5, 0.7)
    cactus = Plant("Cactus", 40, 50, 0.01)

    initial_height = rose.height

    print("=== Garden Plant Growth ===")
    rose.show()

    for day in range(1, 8):
        print(f"=== Day {day} ===")
        rose.grow()
        rose.age()
        rose.show()

    total_growth = round(rose.height - initial_height)

    print(f"Growth this week: {total_growth}")
