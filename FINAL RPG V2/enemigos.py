import random

from personaje import Personaje
from arma import Arma


class EnemigoBase(Personaje):
    """Clase madre de todos los monstruos."""

    PROBABILIDAD_DROP_POCION = 25

    def soltar_pocion(self, jugador):
        """Posibilidad de soltar una poción al morir."""
        if random.randint(1, 100) <= self.PROBABILIDAD_DROP_POCION:
            jugador.agregar_pocion()
            return True
        return False

    def otorgar_recompensa(self, jugador):
        """Entrega monedas aleatorias al jugador al morir."""
        monedas = random.randint(5, 15)
        jugador.agregar_monedas(monedas)
        return monedas


class OrcoTanque(EnemigoBase):
    def __init__(self, nombre):
        # Llamamos al constructor de la madre con mucha vida
        super().__init__(nombre, 150, Arma("Garrote", 5, 15))


class DuendeAsesino(EnemigoBase):
    def __init__(self, nombre):
        super().__init__(nombre, 60, Arma("Dagas", 12, 18))

    def recibir_daño(self, cantidad):
        if random.randint(1, 100) <= 30:
            # ¡Esquivó! Devolvemos 0 para que el Frontend lo muestre.
            return 0
        # Si no esquiva, se comporta como un personaje común
        return super().recibir_daño(cantidad)

class Troll(EnemigoBase):
    def __init__(self, nombre):
        super().__init__(nombre, 100, Arma("Maza", 10, 20))

    def recibir_daño(self, cantidad):
        # El troll tiene una resistencia del 20% al daño
        resistencia = 0.2
        cantidad_reducida = int(cantidad * (1 - resistencia))
        return super().recibir_daño(cantidad_reducida)
