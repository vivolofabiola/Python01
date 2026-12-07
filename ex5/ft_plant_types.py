#!/usr/bin/env python3

class Plant:
    def __init__(self, name, height, age, grow_rate):
        self._name = name
        self._height = height
        self._age = age
        self._grow_rate = grow_rate

    def grow(self):
        self._height += self._grow_rate

    def age(self):
        self._age += 1

    def show(self):
        print(
            f"{self._name}: "
            f"{round(self._height, 1)}cm, "
            f"{self._age} days old"
            )


class Flower(Plant):
    def __init__(self, name, height, age, grow_rate, color):
        super().__init__(name, height, age, grow_rate)
        self.color = color
        self.has_bloomed = False

    def bloom(self):
        self.has_bloomed = True

    def show(self):
        super().show()
        print(f"Color: {self.color}")
        if self.has_bloomed:
            print(f"{self._name} is blooming beautifully!")
        else:
            print(f"{self._name} has not bloomed yet")


class Tree(Plant):
    def __init__(self, name, height, age, grow_rate, trunk_diameter):
        super().__init__(name, height, age, grow_rate)
        self.trunk_diameter = trunk_diameter
        self.has_produced = False

    def produce_shade(self):
        self.has_produced = True
        print(
            f"Tree {self._name} now produces "
            f"a shade of {self._height}cm long and "
            f"{self.trunk_diameter} wide."
            )

    def show(self):
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")


class Vegetable(Plant):
    def __init__(self, name, height, age, grow_rate, harvest_season):
        super().__init__(name, height, age, grow_rate)
        self.nutritional_value = 0
        self.harvest_season = harvest_season

    def show(self):
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutritional_value}")

    def grow(self):
        super().grow()
        self.nutritional_value += 1

    def age(self):
        super().age()
        self.nutritional_value += 1


def main():

    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose = Flower("Rose", 15, 10, 0.5, "red")
    rose.show()
    print(f"[asking the {rose._name.lower()} to bloom]")
    rose.bloom()
    rose.show()

    print("\n=== Tree")
    oak = Tree("Oak", 200.0, 365, 1, 5.0)
    oak.show()
    print(f"[asking the {oak._name.lower()} to produce shade]")
    oak.produce_shade()
    oak.show()

    print("\n=== Vegetable")

    tomato = Vegetable("Tomato", 5.0, 10, 2, "April")
    tomato.show()
    print(f"[make {tomato._name.lower()} grow and age for 20 days]")
    for day in range(20):
        tomato.grow()
        tomato.age()
    tomato.show()


if __name__ == "__main__":
    main()
