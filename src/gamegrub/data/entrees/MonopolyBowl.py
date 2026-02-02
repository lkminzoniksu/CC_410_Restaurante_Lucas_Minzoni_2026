from typing import List,Set
from src.gamegrub.data.enums.Base import Base
from src.gamegrub.data.enums.Toppings import Topping

class MonopolyBowl:
    def __init__(self) -> None:
        self.__spiceBeef: bool = True
        self.__crispyChicken: bool = True
        self.__beans: bool = True
        self.__veggies: bool = True

        #Base
        self.__base: Base = Base.RICE

        #Toppings
        self.__toppings : Set[Topping] = {Topping.ONIONS,
                                          Topping.CHEESE,
                                          Topping.HOT_SAUCE,
                                          Topping.SOUR_CREAM,
                                          Topping.GUACAMOLE,
                                          Topping.CRISPY_STRIPS}

    @property
    def price(self) -> float:
        return 18.65

    @property
    def calories(self) -> int:
        return 1685

    @property
    def base(self) -> Base:
        return self.__base

    @base.setter
    def base(self, value:Base) -> None:
        self.__base = value

    @property
    def spiceBeef(self) -> bool:
        return self.__spiceBeef

    @spiceBeef.setter
    def spiceBeef(self, value:bool) -> None:
        self.__spiceBeef = value

    @property
    def crispyChicken(self) -> bool:
        return self.__crispyChicken

    @crispyChicken.setter
    def crispyChicken(self, value:bool) -> None:
        self.__crispyChicken = value

    @property
    def beans(self) -> bool:
        return self.__beans

    @beans.setter
    def beans(self, value:bool) -> None:
        self.__beans = value

    @property
    def veggies(self) -> bool:
        return self.__veggies

    @veggies.setter
    def veggies(self, value:bool) -> None:
        self.__veggies = value

    @property
    def toppings(self) -> Set[Topping]:
        return self.__toppings.copy()

    def add_toppings(self, value: Topping) -> None:
        self.__toppings.add(value)

    def remove_topping(self, value: Topping) -> None:
        self.__toppings.remove(value)

    @property
    def special_instructions(self) -> List[str]:
        specials: List[str] = []
        if not self.__crispyChicken:
            specials.append("Hold Crispy Chicken")
        if not self.__spiceBeef:
            specials.append("Hold Spicy Beef")
        if not self.__beans:
            specials.append("Hold Beans")
        if not self.__veggies:
            specials.append("Hold Veggies")
        return specials

    def __str__(self) -> str:
        return f"Monopoly Bowl on {self.__base.name.capitalize()}"


    def __eq__(self, value: object) -> bool:
        if isinstance(value, MonopolyBowl):
            return (self.__base == value.base and 
                    self.__spiceBeef == value.spiceBeef and 
                    self.__crispyChicken == value.crispyChicken and
                    self.__beans == value.beans and
                    self.__veggies == value.veggies and
                    self.__toppings == value.toppings)
        else:
            return False
