from typing import Set
from src.gamegrub.data.enums.Size import Size

class CatanSkewers:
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
            return 4.45
        if self.__size == Size.CLASSIC:
            return 6.85
        if self.__size == Size.WINNER:
            return 8.65

    @property
    def calories(self) -> int:
        if self.__size == Size.JUNIOR:
            return 530
        if self.__size == Size.CLASSIC:
            return 815
        if self.__size == Size.WINNER:
            return 1045

    def __str__(self) -> str:
        return f"Catan Skewers: {self.__size.name} Size"

    def __eq__(self, value: object) -> bool:
        if not isinstance(value, CatanSkewers):
            return False
        return self.__size == value.size
