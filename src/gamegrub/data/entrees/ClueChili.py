from typing import List, Set
from src.gamegrub.data.enums.Base import Base
from src.gamegrub.data.enums.Toppings import Topping

class ClueChili:
    def __init__(self) -> None:
        self.__spicyBeef: bool = True
        self.__chili: bool = True
        self.__redSauce: bool = True
        self.__beans: bool = True

        # Base
        self.__base: Base = Base.SPAGHETTI

        # Toppings
        self.__toppings: Set[Topping] = {
            Topping.ONIONS,
            Topping.CHEESE,
            Topping.HOT_SAUCE
        }

    @property
    def price(self) -> float:
        return 10.45

    @property
    def calories(self) -> int:
        return 1165

    @property
    def base(self) -> Base:
        return self.__base

    @base.setter
    def base(self, value: Base) -> None:
        self.__base = value

    @property
    def spicyBeef(self) -> bool:
        return self.__spicyBeef

    @spicyBeef.setter
    def spicyBeef(self, value: bool) -> None:
        self.__spicyBeef = value

    @property
    def chili(self) -> bool:
        return self.__chili

    @chili.setter
    def chili(self, value: bool) -> None:
        self.__chili = value

    @property
    def redSauce(self) -> bool:
        return self.__redSauce

    @redSauce.setter
    def redSauce(self, value: bool) -> None:
        self.__redSauce = value

    @property
    def beans(self) -> bool:
        return self.__beans

    @beans.setter
    def beans(self, value: bool) -> None:
        self.__beans = value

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
        if not self.__spicyBeef:
            specials.append("Hold Spicy Beef")
        if not self.__chili:
            specials.append("Hold Chili")
        if not self.__redSauce:
            specials.append("Hold Red Sauce")
        if not self.__beans:
            specials.append("Hold Beans")
        return specials

    def __str__(self) -> str:
        return f"Clue Chili on {self.__base.name.capitalize()}"


    def __eq__(self, value: object) -> bool:
        if isinstance(value, ClueChili):
            return (self.__base == value.base and
                    self.__spicyBeef == value.spicyBeef and
                    self.__chili == value.chili and
                    self.__redSauce == value.redSauce and
                    self.__beans == value.beans and
                    self.__toppings == value.toppings)
        else:
            return False
