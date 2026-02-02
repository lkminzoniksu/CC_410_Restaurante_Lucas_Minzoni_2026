from enum import Enum

class SodaFlavor(str, Enum):
    COLA = "Cola"
    CHERRY = "Cherry"
    GRAPE = "Grape"
    ORANGE = "Orange"
 
    def __str__(self) -> str:
        return str(self.value)

    def __repr__(self) -> str:
        return str(self)