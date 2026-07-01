import random

from arma import Arma


class Personaje:
    def __init__(self, nombre, salud, arma: Arma, armadura=None):
        self.nombre = nombre
        # La salud es privada (encapsulada)
        self._salud_actual = salud
        self._salud_maxima = salud
        # Composición: el personaje guarda un objeto Arma dentro de sí mismo
        self._arma_equipada = arma
        # Armadura opcional (por defecto None para no romper personajes sin armadura)
        self._armadura_equipada = armadura
        # Inventario: el héroe arranca con 3 pociones
        self._pociones = 3
        self._monedas = 0
        self._mejoras_arma = 0
        self._probabilidad_esquivar = 15

    # ----------------- GETTERS (la salud es privada) -----------------
    def obtener_salud(self):
        return self._salud_actual

    # Alias por compatibilidad: en algunas guías se lo llama así
    def obtener_salud_actual(self):
        return self._salud_actual

    def obtener_salud_maxima(self):
        return self._salud_maxima

    def obtener_cantidad_pociones(self):
        return self._pociones

    def obtener_monedas(self):
        return self._monedas

    def obtener_mejoras_arma(self):
        return self._mejoras_arma

    def obtener_armadura(self):
        return self._armadura_equipada

    def agregar_pocion(self, cantidad=1):
        """Agrega pociones al inventario del personaje."""
        if self._pociones >= 3:
            return False  # No se pueden tener más de 3 pociones
        self._pociones += cantidad
        return True

    def agregar_monedas(self, cantidad):
        self._monedas += cantidad

    def comprar_pocion(self):
        if self._monedas < 10 or self._pociones >= 3:
            return False
        self._monedas -= 10
        self._pociones += 1
        return True

    def mejorar_arma(self):
        if self._mejoras_arma >= 3:
            return False
        costo = 15 * (2 ** self._mejoras_arma)
        if self._monedas < costo:
            return False
        self._monedas -= costo
        self._mejoras_arma += 1
        self._arma_equipada.mejorar(3)
        self._arma_equipada.mejorar(3)
        return True

    def reparar_armadura(self):
        if self._armadura_equipada is None:
            return False
        if self._monedas < 10:
            return False
        if self._armadura_equipada.esta_completa():
            return False
        self._monedas -= 10
        self._armadura_equipada.reparar()
        return True

    # ----------------- MÉTODOS MÁGICOS -----------------
    def __str__(self):
        texto = f"{self.nombre} | Vida: {self._salud_actual}/{self._salud_maxima}"
        if self._arma_equipada is not None:
            texto += f" | Arma: {self._arma_equipada}"
        if self._armadura_equipada is not None:
            texto += f" | Armadura: {self._armadura_equipada}"
        return texto

    def __add__(self, cantidad_curacion):
        """
        Define qué pasa cuando "sumamos" un número al personaje (curación).
        Cada curación consume una poción del inventario.
        """
        if self._pociones > 0:
            self._pociones -= 1
            self._salud_actual += cantidad_curacion
            # Nadie puede tener más del 100% de vida
            if self._salud_actual > self._salud_maxima:
                self._salud_actual = self._salud_maxima
        return self

    # ----------------- COMBATE -----------------
    def recibir_daño(self, cantidad):
        """
        Aplica daño a la salud. Si el personaje tiene armadura, el daño
        pasa primero por ella para reducirse.
        Devuelve el daño realmente aplicado (útil para el historial).
        """
        if random.randint(1, 100) <= self._probabilidad_esquivar:
            return 0

        if self._armadura_equipada is not None:
            cantidad = self._armadura_equipada.absorber_daño(cantidad)

        self._salud_actual -= cantidad
        # No existen personajes con vida negativa
        if self._salud_actual < 0:
            self._salud_actual = 0
        return cantidad

    def atacar(self, enemigo):
        """
        El daño lo calcula el arma equipada. Luego se le pasa al enemigo
        mediante su método recibir_daño (un objeto modifica a otro).
        Devuelve el daño efectivamente recibido por el enemigo.
        """
        daño = self._arma_equipada.calcular_daño()
        daño_aplicado = enemigo.recibir_daño(daño)
        return daño_aplicado
