from typing import Set
from src.gamegrub.data.enums.Size import Size

class PotatoDice:
    def __init__(self) -> None:
        self.__size: Size = Size.JUNIOR  # Default size

    # Sizes
    @property
    def size(self) -> Size:
        return self.__size

    @size.setter
    def size(self, value: Size) -> None:
        self.__size = value

    @property
    def price(self) -> float:
        if self.__size == Size.JUNIOR:
            return 2.75
        if self.__size == Size.CLASSIC:
            return 3.85
        if self.__size == Size.WINNER:
            return 5.35

    @property
    def calories(self) -> int:
        if self.__size == Size.JUNIOR:
            return 350
        if self.__size == Size.CLASSIC:
            return 475
        if self.__size == Size.WINNER:
            return 795

    def __str__(self) -> str:
        return f"Potato Dice: {self.__size.name} Size"

    def __eq__(self, value: object) -> bool:
        if not isinstance(value, PotatoDice):
            return False
        return self.__size == value.size
