from typing import List, Set
from src.gamegrub.data.enums.Size import Size
from src.gamegrub.data.enums.ShakeFlavors import ShakeFlavor

class CandyLakeShake:

    def __init__(self) -> None:
        self.__size: Size = Size.JUNIOR
        self.__flavors: Set[ShakeFlavor] = {ShakeFlavor.CHOCOLATE}

    @property
    def size(self) -> Size:
        return self.__size

    @size.setter
    def size(self, value: Size) -> None:
        self.__size = value

    @property
    def price(self) -> float:
        if self.__size == Size.JUNIOR:
            return 5.75
        elif self.__size == Size.CLASSIC:
            return 7.45
        elif self.__size == Size.WINNER:
            return 9.55

    @property
    def calories(self) -> int:
        if self.__size == Size.JUNIOR:
            return 770
        elif self.__size == Size.CLASSIC:
            return 1215
        elif self.__size == Size.WINNER:
            return 1465

    @property
    def flavor(self) -> Set[ShakeFlavor]:
        return self.__flavors.copy()

    @flavor.setter
    def flavor(self, value: Set[ShakeFlavor]) -> None:
        self.__flavors = value

    @property
    def special_instructions(self) -> List[str]:
        instructions: List[str] = []

        # Default flavor is Chocolate
        if ShakeFlavor.CHOCOLATE not in self.__flavors:
            instructions.append("Hold Chocolate")
        if ShakeFlavor.VANILLA in self.__flavors:
            instructions.append("Add Vanilla")
        if ShakeFlavor.STRAWBERRY in self.__flavors:
            instructions.append("Add Strawberry")

        return instructions

    def __str__(self) -> str:
        return f"{self.__size.name.capitalize()} Candy Lake Shake"

    def __eq__(self, value: object) -> bool:
        if not isinstance(value, CandyLakeShake):
            return False
        return self.__size == value.size and self.__flavors == value.flavor
