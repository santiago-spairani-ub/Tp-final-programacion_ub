"""
main.py
-------
Punto de entrada del juego. Ejecutar este archivo para jugar.

    python main.py
"""

from interfaz import RpgApp


def main():
    juego = RpgApp()
    juego.iniciar()


if __name__ == "__main__":
    main()
