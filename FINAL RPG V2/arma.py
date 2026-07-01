"""
arma.py
-------
Clase Arma (Misión 2: Arsenal y Resiliencia - Fase 2 "La Forja").

Es un objeto independiente que se encarga del daño. Más adelante, un
Personaje guardará un Arma dentro de sí mismo (Composición).
"""

import random


class Arma:
    def __init__(self, nombre, daño_minimo, daño_maximo):
        # Atributos encapsulados (privados) con guion bajo
        self._nombre = nombre
        self._daño_minimo = daño_minimo
        self._daño_maximo = daño_maximo

    def __str__(self):
        # Ejemplo: "Espada Larga (Daño: 10-20)"
        return f"{self._nombre} (Daño: {self._daño_minimo}-{self._daño_maximo})"

    def calcular_daño(self):
        """Devuelve un número entero aleatorio entre el daño mínimo y el máximo."""
        return random.randint(self._daño_minimo, self._daño_maximo)
    
    def mejorar(self, incremento):
        """Aumenta el daño mínimo y máximo del arma en la cantidad indicada."""
        self._daño_minimo += incremento
        self._daño_maximo += incremento
