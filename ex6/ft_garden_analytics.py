#!/usr/bin/env python3

class Plant:
    class Statistics:
        def __init__(self):
            self._age_calls = 0
            self._grow_calls = 0
            self._show_calls = 0

        def increment_age_calls(self):
            self._age_calls += 1

        def increment_grow_calls(self):
            self._grow_calls += 1

        def increment_show_calls(self):
            self._show_calls += 1

        def display(self):
            print(
                f"Stats: {self._grow_calls} grow, "
                f"{self._age_calls} age, "
                f"{self._show_calls} show"
            )

    def __init__(self, name, height, age, grow_rate):
        self._name = name
        self._height = height
        self._age = age
        self._grow_rate = grow_rate

        self._statistics = Plant.Statistics()

    def grow(self):
        self._statistics.increment_grow_calls()
        self._height += self._grow_rate

    def age(self):
        self._statistics.increment_age_calls()
        self._age += 1

    def show(self):
        self._statistics.increment_show_calls()
        print(
            f"{self._name}: "
            f"{round(self._height, 1)}cm, "
            f"{self._age} days old"
            )

    @staticmethod
    def is_older_than_year(age):
        return age > 365

    @classmethod
    def create_anonymous(cls):
        return cls("Unknown plant", 0.0, 0, 1.0)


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


class Seed(Flower):
    def __init__(self, name, height, age, grow_rate, color):
        super().__init__(name, height, age, grow_rate, color)
        self.seeds = 0

    def bloom(self):
        super().bloom()
        self.seeds = 42

    def show(self):
        super().show()
        print(f"Seeds: {self.seeds}")


class Tree(Plant):

    class Statistics(Plant.Statistics):
        def __init__(self):
            super().__init__()
            self._shade_calls = 0

        def increment_shade_calls(self):
            self._shade_calls += 1

        def display(self):
            super().display()
            print(f"{self._shade_calls} shade")

    def __init__(self, name, height, age, grow_rate, trunk_diameter):
        super().__init__(name, height, age, grow_rate)
        self._statistics = Tree.Statistics()
        self.trunk_diameter = trunk_diameter
        self.has_produced = False

    def produce_shade(self):
        self._statistics.increment_shade_calls()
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


def display_plant_statistics(plant):
    print(f"[statistics for {plant._name}]")
    plant.display_statistics()


def main():

    print("=== Garden statistics ===")

    oak = Tree("Oak", 200.0, 365, 1, 5.0)
    print("=== Check year-old")
    if Plant.is_older_than_year(oak._age):
        print(f"Is {oak._age} more than one year? -> True")
    else:
        print(f"Is {oak._age} more than one year? -> False")

    print("=== Flower")
    rose = Flower("Rose", 15, 10, 0.5, "red")
    rose.show()
    display_plant_statistics(rose)
    rose.bloom()
    rose.show()

    print("\n=== Tree")
    oak.show()
    print(f"[asking the {oak._name.lower()} to produce shade]")
    oak.produce_shade()
    oak.show()

    print("\n=== Vegetable")
    tomato = Vegetable("Tomato", 5.0, 10, 2, "April")
    tomato.show()
    display_plant_statistics(tomato)
    for day in range(20):
        tomato.grow()
        tomato.age()
    tomato.show()

    print("\n=== Seed")
    sunflower = Seed("Sunflower", 80, 45, 4, "yellow")
    sunflower.show()
    print(f"[make {sunflower._name.lower()} grow, age and bloom]")
    sunflower.bloom()
    sunflower.show()

    print("\n=== Anonymous")
    anonymous = Plant.create_anonymous()
    anonymous.show()
    print(f"[statistics for {anonymous._name}]")


if __name__ == "__main__":
    main()
