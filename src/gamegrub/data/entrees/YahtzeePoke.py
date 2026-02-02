from typing import List, Set
from src.gamegrub.data.enums.Base import Base
from src.gamegrub.data.enums.Toppings import Topping

class YahtzeePoke:
    def __init__(self) -> None:
        self.__tuna: bool = True
        self.__veggies: bool = True
        self.__seaweed: bool = True

        # Base
        self.__base: Base = Base.RICE

        # Toppings
        self.__toppings: Set[Topping] = {
            Topping.GUACAMOLE,
            Topping.SOY_SAUCE,
            Topping.HOT_SAUCE,
            Topping.CRISPY_STRIPS
        }

    @property
    def price(self) -> float:
        return 15.25

    @property
    def calories(self) -> int:
        return 785

    @property
    def base(self) -> Base:
        return self.__base

    @base.setter
    def base(self, value: Base) -> None:
        self.__base = value

    @property
    def tuna(self) -> bool:
        return self.__tuna

    @tuna.setter
    def tuna(self, value: bool) -> None:
        self.__tuna = value

    @property
    def veggies(self) -> bool:
        return self.__veggies

    @veggies.setter
    def veggies(self, value: bool) -> None:
        self.__veggies = value

    @property
    def seaweed(self) -> bool:
        return self.__seaweed

    @seaweed.setter
    def seaweed(self, value: bool) -> None:
        self.__seaweed = value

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
        if not self.__tuna:
            specials.append("Hold Tuna")
        if not self.__veggies:
            specials.append("Hold Veggies")
        if not self.__seaweed:
            specials.append("Hold Seaweed")
        return specials

    def __str__(self) -> str:
        return f"Yahtzee Poké on {self.__base.name.capitalize()}"


    def __eq__(self, value: object) -> bool:
        if isinstance(value, YahtzeePoke):
            return (self.__base == value.base and
                    self.__tuna == value.tuna and
                    self.__veggies == value.veggies and
                    self.__seaweed == value.seaweed and
                    self.__toppings == value.toppings)
        else:
            return False
