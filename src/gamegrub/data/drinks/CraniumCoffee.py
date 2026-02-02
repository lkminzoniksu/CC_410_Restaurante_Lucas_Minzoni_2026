from typing import List, Set
from src.gamegrub.data.enums.Size import Size
from src.gamegrub.data.enums.ShakeFlavors import ShakeFlavor
class CraniumCoffee:

    def __init__(self) -> None:
        # Default size is Junior
        self.__size: Size = Size.JUNIOR

        # Flavors: Milk is default
        self.__flavors: Set[ShakeFlavor] = {ShakeFlavor.MILK}

    @property
    def size(self) -> Size:
        return self.__size

    @size.setter
    def size(self, value: Size) -> None:
        self.__size = value

    @property
    def price(self) -> float:
        if self.__size == Size.JUNIOR:
            return 4.35
        elif self.__size == Size.CLASSIC:
            return 5.25
        elif self.__size == Size.WINNER:
            return 6.00

    @property
    def calories(self) -> int:
        if self.__size == Size.JUNIOR:
            return 380
        elif self.__size == Size.CLASSIC:
            return 495
        elif self.__size == Size.WINNER:
            return 585

    @property
    def flavor(self) -> Set[ShakeFlavor]:
        return self.__flavors.copy()

    @flavor.setter
    def flavor(self, value: Set[ShakeFlavor]) -> None:
        self.__flavors = value

    @property
    def special_instructions(self) -> List[str]:
        instructions: List[str] = []

        # Default flavor is Milk
        if ShakeFlavor.MILK not in self.__flavors:
            instructions.append("Hold Milk")
        if ShakeFlavor.CARAMEL in self.__flavors:
            instructions.append("Add Caramel")
        if ShakeFlavor.CHOCOLATE in self.__flavors:
            instructions.append("Add Chocolate")
        if ShakeFlavor.MINT in self.__flavors:
            instructions.append("Add Mint")

        return instructions

    def __str__(self) -> str:
        return f"{self.__size.name.capitalize()} Cranium Coffee"

    def __eq__(self, value: object) -> bool:
        if not isinstance(value, CraniumCoffee):
            return False
        return self.__size == value.size and self.__flavors == value.flavor
