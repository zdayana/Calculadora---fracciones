from math import gcd


class Fraccion:
    def __init__(self, numerador: int, denominador: int):
        if denominador == 0:
            raise ZeroDivisionError("El denominador no puede ser cero.")
        signo = -1 if denominador < 0 else 1
        self.n = signo * numerador
        self.d = signo * denominador
        self._simplificar()

    def _simplificar(self):
        g = gcd(abs(self.n), abs(self.d)) 
        self.n //= g
        self.d //= g

    # Representación 

    def __str__(self) -> str:
      #  if self.d == 1:
       #     return str(self.n)   # ← devuelve "2" en vez de "2/1"
        return f"{self.n}/{self.d}"

    def __repr__(self) -> str:
        return f"Fraccion({self.n}, {self.d})"

    #suma
    def __add__(self, other: "Fraccion") -> "Fraccion":
        return Fraccion(
            self.n * other.d + other.n * self.d,
            self.d * other.d,
        )
    #resta
    def __sub__(self, other: "Fraccion") -> "Fraccion":
        return Fraccion(
            self.n * other.d - other.n * self.d,
            self.d * other.d,
        )
        
    #multiplicacion
    def __mul__(self, other: "Fraccion") -> "Fraccion":
        return Fraccion(self.n * other.n, self.d * other.d)
    
    #division
    def __truediv__(self, other: "Fraccion") -> "Fraccion":
        if other.n == 0:
            raise ZeroDivisionError("División entre cero.")
        return Fraccion(self.n * other.d, self.d * other.n) 
   
    #  Comparación 
    def _valor(self) -> float:
        return self.n / self.d   # numerador dividido por denominador 

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Fraccion):
            return NotImplemented
        return self.n * other.d == other.n * self.d    # multiplica cruzado

    def __lt__(self, other: "Fraccion") -> bool:
        return self.n * other.d < other.n * self.d

    def __le__(self, other: "Fraccion") -> bool:
        return self == other or self < other

    def __gt__(self, other: "Fraccion") -> bool:
        return not self <= other

    def __ge__(self, other: "Fraccion") -> bool:
        return not self < other
    
    