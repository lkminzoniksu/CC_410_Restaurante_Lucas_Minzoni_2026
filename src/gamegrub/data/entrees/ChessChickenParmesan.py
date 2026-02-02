from typing import List, Set
from src.gamegrub.data.enums.Base import Base
from src.gamegrub.data.enums.Toppings import Topping

class ChessChickenParmesan:
    def __init__(self) -> None:
        self.__crispyChicken: bool = True
        self.__redSauce: bool = True

        # Base
        self.__base: Base = Base.SPAGHETTI

        # Toppings
        self.__toppings: Set[Topping] = {
            Topping.CHEESE,
            Topping.FRESH_HERBS
        }

    @property
    def price(self) -> float:
        return 13.65

    @property
    def calories(self) -> int:
        return 1555

    @property
    def base(self) -> Base:
        return self.__base

    @base.setter
    def base(self, value: Base) -> None:
        self.__base = value

    @property
    def crispyChicken(self) -> bool:
        return self.__crispyChicken

    @crispyChicken.setter
    def crispyChicken(self, value: bool) -> None:
        self.__crispyChicken = value

    @property
    def redSauce(self) -> bool:
        return self.__redSauce

    @redSauce.setter
    def redSauce(self, value: bool) -> None:
        self.__redSauce = value

    @property
    def toppings(self) -> Set[Topping]:
        return self.__toppings.copy()

    def add_topping(self, value: Topping) -> None:
        self.__toppings.add(value)

    def remove_topping(self, value: Topping) -> None:
        self.__toppings.remove(value)

    @property
    def special_instructions(self) -> List[str]:
        specials: List[str] = []
        if not self.__crispyChicken:
            specials.append("Hold Crispy Chicken")
        if not self.__redSauce:
            specials.append("Hold Red Sauce")
        return specials

    def __str__(self) -> str:
        return f"Chess Chicken Parmesan on {self.__base.name.capitalize()}"

    def __eq__(self, value: object) -> bool:
        if isinstance(value, ChessChickenParmesan):
            return (self.__base == value.base and
                    self.__crispyChicken == value.crispyChicken and
                    self.__redSauce == value.redSauce and
                    self.__toppings == value.toppings)
        else:
            return False
