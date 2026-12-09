#!/usr/bin/env python3


class Plant:
    def __init__(
            self,
            name: str,
            height: float,
            age: int
            ) -> None:
        self._name = name
        self._height = height
        self._age = age

    def get_height(self) -> float:
        return self._height
        # Return the height

    def get_age(self) -> int:
        return self._age
        # Return the age

    def set_height(self, height) -> None:
        if height < 0:
            print("Error: height can't be negative")
        else:
            self._height = height
        # Validate and update height

    def set_age(self, age) -> None:
        if age < 0:
            print("Error: age can't be negative")
        else:
            self._age = age
        # Validate and update age

    def show(self) -> None:
        print(
            f"{self._name}: "
            f"{round(self._height, 1)}cm, "
            f"{self._age} days old"
            )


def main() -> None:
    print("=== Garden Security System ===")

    rose = Plant("Rose", 15.0, 10)

    print("Plant created: ", end="")
    rose.show()

    rose.set_height(25)
    print(f"Height updated: {rose.get_height()}cm")

    rose.set_age(30)
    print(f"Age updated: {rose.get_age()} days")

    rose.set_height(-5)
    print("Height update rejected")

    rose.set_age(-10)
    print("Age update rejected")

    print("Current state: ", end="")
    rose.show()


if __name__ == "__main__":
    main()
