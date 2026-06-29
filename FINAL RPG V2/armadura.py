"""
armadura.py
-----------
Clase Armadura (Misión 2 - Fase 5 "La Armadura del Jefe Final").

Sistema de defensa: absorbe parte del daño entrante antes de que el
Personaje pierda salud.
"""


class Armadura:
    def __init__(self, nombre, resistencia):
        # Guardados de forma encapsulada (privada)
        self._nombre = nombre
        self._resistencia = resistencia

    def __str__(self):
        return f"{self._nombre} (Resistencia: {self._resistencia})"

    def absorber_daño(self, daño_entrante):
        """
        Resta la resistencia al daño entrante.
        - Si el resultado es menor a 0, devuelve 0 (absorbió todo el golpe).
        - Si es mayor, devuelve el daño sobrante.
        """
        daño_sobrante = daño_entrante - self._resistencia
        if daño_sobrante < 0:
            return 0
        return daño_sobrante
