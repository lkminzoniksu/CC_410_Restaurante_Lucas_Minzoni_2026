from typing import Set
from src.gamegrub.data.enums.Size import Size

class RiskBites:
    def __init__(self) -> None:
        self.__size: Size = Size.JUNIOR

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
            return 3.95
        if self.__size == Size.CLASSIC:
            return 5.15
        if self.__size == Size.WINNER:
            return 6.95

    @property
    def calories(self) -> int:
        if self.__size == Size.JUNIOR:
            return 480
        if self.__size == Size.CLASSIC:
            return 755
        if self.__size == Size.WINNER:
            return 940

    def __str__(self) -> str:
        return f"Risk Bites: {self.__size.name} Size"

    def __eq__(self, value: object) -> bool:
        if not isinstance(value, RiskBites):
            return False
        return self.__size == value.size
