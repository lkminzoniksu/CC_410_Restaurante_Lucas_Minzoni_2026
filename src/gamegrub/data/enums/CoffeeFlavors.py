from enum import Enum

class CoffeeFlavor(str, Enum):
    MILK = "Milk"
    CARAMEL = "Caramel"
    CHOCOLATE = "Chocolate"
    MINT = "Mint"    
 
    def __str__(self) -> str:
        return str(self.value)

    def __repr__(self) -> str:
        return str(self)