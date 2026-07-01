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
        self._resistencia_maxima = resistencia
        self._resistencia_actual = resistencia

    def __str__(self):
        return f"{self._nombre} (Resistencia: {self._resistencia_actual}/{self._resistencia_maxima})"

    def obtener_resistencia_actual(self):
        return self._resistencia_actual

    def obtener_resistencia_maxima(self):
        return self._resistencia_maxima

    def esta_completa(self):
        return self._resistencia_actual >= self._resistencia_maxima

    def absorber_daño(self, daño_entrante):
        """
        Resta la resistencia actual al daño entrante.
        - Si la armadura ya está rota, no absorbe nada.
        - Devuelve el daño sobrante que llega a la salud del personaje.
        """
        if self._resistencia_actual <= 0:
            return daño_entrante

        absorvido = min(daño_entrante, self._resistencia_actual)
        self._resistencia_actual -= absorvido
        return daño_entrante - absorvido

    def reparar(self):
        """Restaura la armadura a su resistencia máxima."""
        self._resistencia_actual = self._resistencia_maxima
