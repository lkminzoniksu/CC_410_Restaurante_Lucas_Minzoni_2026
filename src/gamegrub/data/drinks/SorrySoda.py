from typing import List, Set
from src.gamegrub.data.enums.Size import Size
from src.gamegrub.data.enums.ShakeFlavors import ShakeFlavor

class SorrySoda:
    
    def __init__(self) -> None:
        # Default size is Junior
        self.__size: Size = Size.JUNIOR

        # Flavors: Cola is default
        self.__flavors: Set[ShakeFlavor] = {ShakeFlavor.COLA}

    @property
    def size(self) -> Size:
        return self.__size

    @size.setter
    def size(self, value: Size) -> None:
        self.__size = value

    @property
    def price(self) -> float:
        if self.__size == Size.JUNIOR:
            return 2.55
        elif self.__size == Size.CLASSIC:
            return 3.85
        elif self.__size == Size.WINNER:
            return 5.35

    @property
    def calories(self) -> int:
        if self.__size == Size.JUNIOR:
            return 370
        elif self.__size == Size.CLASSIC:
            return 535
        elif self.__size == Size.WINNER:
            return 765

    @property
    def flavor(self) -> Set[ShakeFlavor]:
        return self.__flavors.copy()

    @flavor.setter
    def flavor(self, value: Set[ShakeFlavor]) -> None:
        self.__flavors = value

    @property
    def special_instructions(self) -> List[str]:
        instructions: List[str] = []

        # Default flavor is Cola
        if ShakeFlavor.COLA not in self.__flavors:
            instructions.append("Hold Cola")
        if ShakeFlavor.CHERRY in self.__flavors:
            instructions.append("Add Cherry")
        if ShakeFlavor.GRAPE in self.__flavors:
            instructions.append("Add Grape")
        if ShakeFlavor.ORANGE in self.__flavors:
            instructions.append("Add Orange")

        return instructions

    def __str__(self) -> str:
        return f"{self.__size.name.capitalize()} Sorry Soda"

    def __eq__(self, value: object) -> bool:
        if not isinstance(value, SorrySoda):
            return False
        return self.__size == value.size and self.__flavors == value.flavor
