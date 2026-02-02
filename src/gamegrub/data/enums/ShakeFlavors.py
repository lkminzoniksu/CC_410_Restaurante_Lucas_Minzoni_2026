from enum import Enum

class ShakeFlavor(str, Enum):
    CHOCOLATE = "Chocolate"
    VANILLA = "Vanilla"
    STRAWBERRY = "Strawberry"

    def __str__(self) -> str:
        return str(self.value)

    def __repr__(self) -> str:
        return str(self)