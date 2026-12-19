from abc import ABC, abstractmethod

class Mascota(ABC):
    """Clase abstracta que representa una mascota con sus datos básicos."""

    def __init__(self, nombre: str, especie: str, edad: int) -> None:
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self) -> None:
        """Muestra la información registrada de la mascota."""
        unidad = "año" if self.edad == 1 else "años"
        print(f"Nombre: {self.nombre} | Especie: {self.especie} | Edad: {self.edad} {unidad}")

    @abstractmethod
    def hacer_sonido(self) -> str:
        """Abstracción del sonido característico de cada especie."""

class Perro(Mascota):
    def __init__(self, nombre: str, edad: int) -> None:
        super().__init__(nombre=nombre, especie="Perro", edad=edad)

    def hacer_sonido(self) -> str:
        return "¡Guau, guau!"

class Gato(Mascota):
    def __init__(self, nombre: str, edad: int) -> None:
        super().__init__(nombre=nombre, especie="Gato", edad=edad)

    def hacer_sonido(self) -> str:
        return "¡Miau!"