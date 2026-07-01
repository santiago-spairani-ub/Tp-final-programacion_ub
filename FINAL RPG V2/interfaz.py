"""
interfaz.py
-----------
Frontend del juego con Tkinter (Clase 1 de Tkinter + Misión Final + RPG Avanzado).

La interfaz SOLO muestra lo que el motor (Backend) ya calculó. Incluye:
  - Ventana principal y escenario
  - Nombres y barras de vida (ttk.Progressbar)   -> Misión Final Fases 3-4 / Bonus 2
  - Botón Atacar y botón Curarse                  -> Misión Final Fase 5 / Bonus 1
  - Historial de combate (tk.Text)                -> Misión Final Fase 8
  - Turno automático de la CPU                    -> Misión Final Fase 9
  - Detección de ganador (messagebox)             -> Misión Final Fase 10
  - Inventario de pociones (desactiva el botón)   -> RPG Avanzado Fase 1
  - Animación con .place() y .after()             -> RPG Avanzado Fase 3
  - Mecánica de Hordas (enemigo aleatorio)        -> RPG Avanzado Desafío Final
"""

import random
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

from personaje import Personaje
from arma import Arma
from armadura import Armadura
from enemigos import OrcoTanque, DuendeAsesino, Troll


class RpgApp:
    # Constantes de animación (coordenadas en píxeles)
    X_ORIGEN_HEROE = 60
    X_DESTINO_HEROE = 470
    Y_AVATAR = 50
    CURACION_POR_POCION = 30

    def __init__(self):
        # ---------- Ventana principal (Fase 1) ----------
        self.ventana = tk.Tk()
        self.ventana.title("Caballeros del Sur - RPG")
        self.ventana.geometry("780x600")
        self.ventana.resizable(False, False)
        self.ventana.configure(bg="#222831")

        # ---------- Backend: crear personajes (Fase 2) ----------
        self.heroe = Personaje(
            "Arturo",
            120,
            Arma("Espada Larga", 20, 300),
            Armadura("Cota de Malla", 100),
        )
        self.monstruo = self._crear_enemigo_aleatorio()

        # Estado de la partida
        self.hordas_superadas = 1
        self.juego_terminado = False
        self.animando = False  # evita clicks mientras se anima un turno
        self.tienda_abierta = False
        self.intro_frame = None

        # ---------- Construir la interfaz ----------
        # self._construir_interfaz()
        # self.actualizar_graficos()
        # self.log_escribir(f"⚔️ ¡Comienza la batalla contra {self.monstruo.nombre}!")

        # ---------- Introducción inicial ----------
        self._mostrar_intro_historia()

    def _mostrar_intro_historia(self):
        """Muestra la historia inicial sobre la ventana principal."""
        self.intro_frame = tk.Frame(self.ventana, bg="#2b2b2b")
        self.intro_frame.pack(expand=True, fill="both")

        # Contenedor centrado
        contenido = tk.Frame(self.intro_frame, bg="#2b2b2b")
        contenido.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(
            contenido,
            text="🏛️ Arena de los Muertos",
            font=("Arial", 18, "bold"),
            fg="#ffd54f",
            bg="#2b2b2b",
        ).pack(pady=(0, 18))

        tk.Label(
            contenido,
            text=(
                "Eres Arturo, un gladiador condenado a combatir en una arena de duelo.\n"
                "Cada ronda te enfrenta a un monstruo terrible, y solo la victoria continua "
                "te acercará a la libertad.\n\n"
                "Si superas 10 rondas, la puerta de la arena se abrirá para ti."
            ),
            font=("Arial", 11),
            fg="white",
            bg="#2b2b2b",
            justify="center",
            wraplength=420,
        ).pack(pady=(0, 28))

        tk.Button(
            contenido,
            text="⚔️ Comenzar la aventura",
            font=("Arial", 11, "bold"),
            bg="#00adb5",
            fg="white",
            command=self._iniciar_juego_desde_intro,
        ).pack()

    def _iniciar_juego_desde_intro(self):
        if self.intro_frame is not None:
            self.intro_frame.destroy()
            self.intro_frame = None
        self._construir_interfaz()
        self.actualizar_graficos()
        self.log_escribir(f"⚔️ ¡Comienza la batalla contra {self.monstruo.nombre}!")

    # ============================================================
    #  CONSTRUCCIÓN DE LA INTERFAZ
    # ============================================================
    def _construir_interfaz(self):
        # --- Escenario: aquí se mueven los avatares con .place() ---
        self.escenario = tk.Frame(self.ventana, width=740, height=170, bg="#1b1b2f")
        self.escenario.pack(pady=12)
        self.escenario.pack_propagate(False)

        self.lbl_avatar_heroe = tk.Label(
            self.escenario, text="⚔️", font=("Arial", 48), bg="#1b1b2f"
        )
        self.lbl_avatar_heroe.place(x=self.X_ORIGEN_HEROE, y=self.Y_AVATAR)

        self.lbl_avatar_enemigo = tk.Label(
            self.escenario, text="👹", font=("Arial", 48), bg="#1b1b2f"
        )
        self.lbl_avatar_enemigo.place(x=600, y=self.Y_AVATAR)

        self.lbl_arma_animada = tk.Label(
            self.escenario, text="", font=("Arial", 28), bg="#1b1b2f"
        )
        self.lbl_arma_animada.place_forget()

        # --- Panel de información (nombres + vida + barras) ---
        info = tk.Frame(self.ventana, bg="#222831")
        info.pack(pady=4)

        # Columna del héroe
        self.lbl_heroe = tk.Label(
            info, text=self.heroe.nombre, font=("Arial", 14, "bold"),
            fg="#00adb5", bg="#222831"
        )
        self.lbl_heroe.grid(row=0, column=0, padx=50)
        self.barra_heroe = ttk.Progressbar(info, length=260)
        self.barra_heroe.grid(row=1, column=0, padx=50)
        self.lbl_vida_heroe = tk.Label(
            info, text="", font=("Arial", 11), fg="white", bg="#222831"
        )
        self.lbl_vida_heroe.grid(row=2, column=0, padx=50)

        # Columna del enemigo
        self.lbl_enemigo = tk.Label(
            info, text=self.monstruo.nombre, font=("Arial", 14, "bold"),
            fg="#ff5722", bg="#222831"
        )
        self.lbl_enemigo.grid(row=0, column=1, padx=50)
        self.barra_enemigo = ttk.Progressbar(info, length=260)
        self.barra_enemigo.grid(row=1, column=1, padx=50)
        self.lbl_vida_enemigo = tk.Label(
            info, text="", font=("Arial", 11), fg="white", bg="#222831"
        )
        self.lbl_vida_enemigo.grid(row=2, column=1, padx=50)

        # Contador de hordas
        self.lbl_hordas = tk.Label(
            self.ventana, text="Ronda: 0",
            font=("Arial", 10), fg="#eeeeee", bg="#222831"
        )
        self.lbl_hordas.pack(pady=2)

        self.lbl_monedas = tk.Label(
            self.ventana, text="Monedas: 0",
            font=("Arial", 10), fg="#ffd54f", bg="#222831"
        )
        self.lbl_monedas.pack(pady=1)

        # --- Botones de acción ---
        controles = tk.Frame(self.ventana, bg="#222831")
        controles.pack(pady=10)

        self.btn_atacar = tk.Button(
            controles, text="⚔️ ATACAR", width=16, height=2,
            font=("Arial", 11, "bold"), bg="#00adb5", fg="white",
            command=self.click_atacar
        )
        self.btn_atacar.grid(row=0, column=0, padx=12)

        self.btn_curar = tk.Button(
            controles, text="🧪 CURARSE (3)", width=18, height=2,
            font=("Arial", 11, "bold"), bg="#4caf50", fg="white",
            command=self.click_curar
        )
        self.btn_curar.grid(row=0, column=1, padx=12)

        self.btn_reintentar = tk.Button(
            controles, text="🔁 REINTENTAR", width=16, height=2,
            font=("Arial", 11, "bold"), bg="#ff9800", fg="white",
            command=self.reiniciar_partida, state="disabled"
        )
        self.btn_reintentar.grid(row=0, column=2, padx=12)

        # --- Historial de combate ---
        self.txt_log = tk.Text(
            self.ventana, width=88, height=9, state="disabled",
            bg="#0f0f1a", fg="#dddddd", font=("Consolas", 10)
        )
        self.txt_log.pack(pady=10)

    # ============================================================
    #  UTILIDADES DE PANTALLA
    # ============================================================
    def log_escribir(self, mensaje):
        """Agrega una línea al historial de combate."""
        self.txt_log.config(state="normal")
        self.txt_log.insert(tk.END, mensaje + "\n")
        self.txt_log.see(tk.END)
        self.txt_log.config(state="disabled")

    def actualizar_graficos(self):
        """Refresca barras, textos de vida y estado del botón de pociones."""
        # Héroe
        self.barra_heroe["maximum"] = self.heroe.obtener_salud_maxima()
        self.barra_heroe["value"] = self.heroe.obtener_salud()
        self.lbl_vida_heroe.config(
            text=f"Vida: {self.heroe.obtener_salud()}/{self.heroe.obtener_salud_maxima()}"
        )

        # Enemigo
        self.lbl_enemigo.config(text=self.monstruo.nombre)
        self.barra_enemigo["maximum"] = self.monstruo.obtener_salud_maxima()
        self.barra_enemigo["value"] = self.monstruo.obtener_salud()
        self.lbl_vida_enemigo.config(
            text=f"Vida: {self.monstruo.obtener_salud()}/{self.monstruo.obtener_salud_maxima()}"
        )

        # Avatar del enemigo según su tipo (polimorfismo visual)
        if isinstance(self.monstruo, OrcoTanque):
            self.lbl_avatar_enemigo.config(text="👹")
        elif isinstance(self.monstruo, DuendeAsesino):
            self.lbl_avatar_enemigo.config(text="🧝")
        elif isinstance(self.monstruo, Troll):
            self.lbl_avatar_enemigo.config(text="🚬🗿")


        # Ronda
        self.lbl_hordas.config(text=f"Ronda: {self.hordas_superadas}")
        self.lbl_monedas.config(text=f"Monedas: {self.heroe.obtener_monedas()}")

        # Botón de pociones: si no quedan, se desactiva (Fase 1 Avanzado)
        pociones = self.heroe.obtener_cantidad_pociones()
        if pociones == 0:
            self.btn_curar.config(text="❌ SIN POCIONES", state="disabled")
        else:
            self.btn_curar.config(text=f"🧪 CURARSE ({pociones})")

    # ============================================================
    #  ACCIÓN: ATACAR (con animación)
    # ============================================================
    def click_atacar(self):
        if self.juego_terminado or self.animando:
            return
        self._bloquear_botones()
        self.animar_avance_heroe(self.X_ORIGEN_HEROE)

    def animar_avance_heroe(self, x_actual):
        """El héroe se desplaza hacia el enemigo (animación con .after + .place)."""
        if x_actual < self.X_DESTINO_HEROE:
            x_actual += 20
            self.lbl_avatar_heroe.place(x=x_actual, y=self.Y_AVATAR)
            self.ventana.after(15, lambda: self.animar_avance_heroe(x_actual))
        else:
            self.animar_ataque_heroe(x_actual)

    def animar_regreso_heroe(self, x_actual):
        """El héroe regresa a su posición inicial."""
        if x_actual > self.X_ORIGEN_HEROE:
            x_actual -= 20
            self.lbl_avatar_heroe.place(x=x_actual, y=self.Y_AVATAR)
            self.ventana.after(15, lambda: self.animar_regreso_heroe(x_actual))
        else:
            self.lbl_avatar_heroe.place(x=self.X_ORIGEN_HEROE, y=self.Y_AVATAR)
            self.terminar_turno_jugador()

    def animar_ataque_heroe(self, x_actual):
        """Muestra la espada del héroe, el efecto de abanico y el knockback del enemigo."""
        origen_x = self.lbl_avatar_heroe.winfo_x() + 20
        origen_y = self.lbl_avatar_heroe.winfo_y() + 20
        destino_x = self.lbl_avatar_enemigo.winfo_x() + 10
        destino_y = self.lbl_avatar_enemigo.winfo_y() + 20
        self._animar_arma_hacia_objetivo(
            "🗡️",
            origen_x,
            origen_y,
            destino_x,
            destino_y,
            lambda: self._finalizar_ataque_heroe(x_actual),
        )

    def _finalizar_ataque_heroe(self, x_actual):
        self.ejecutar_ataque_heroe()
        self._animar_knockback(self.lbl_avatar_enemigo, -20)
        self._animar_abanico(self.lbl_avatar_enemigo.winfo_x() + 20, self.lbl_avatar_enemigo.winfo_y() + 20, "#ffd54f")
        self.ventana.after(220, lambda: self.animar_regreso_heroe(x_actual))

    def ejecutar_ataque_heroe(self):
        daño = self.heroe.atacar(self.monstruo)
        if daño == 0:
            self.log_escribir(
                f"{self.heroe.nombre} atacó, pero {self.monstruo.nombre} esquivó/bloqueó el golpe!"
            )
        else:
            self.log_escribir(
                f"{self.heroe.nombre} atacó: {self.monstruo.nombre} perdió {daño} HP."
            )
        self.actualizar_graficos()

    # ============================================================
    #  ACCIÓN: CURARSE
    # ============================================================
    def click_curar(self):
        if self.juego_terminado or self.animando:
            return
        if self.heroe.obtener_cantidad_pociones() == 0:
            return

        self._bloquear_botones()
        self._animar_curacion()

        # Curación usando el método mágico __add__ (consume una poción)
        self.ventana.after(220, self._aplicar_curacion)

    def _aplicar_curacion(self):
        self.heroe + self.CURACION_POR_POCION
        self.log_escribir(
            f"{self.heroe.nombre} usó una poción y recuperó vida. "
            f"(Quedan {self.heroe.obtener_cantidad_pociones()})"
        )
        self.actualizar_graficos()

        # Curarse consume el turno: ahora ataca el enemigo
        self.ventana.after(450, self.turno_enemigo)

    # ============================================================
    #  TURNOS Y FIN DE JUEGO
    # ============================================================
    def terminar_turno_jugador(self):
        """Tras el ataque del héroe: ¿murió el enemigo? si no, ataca la CPU."""
        if self.monstruo.obtener_salud() <= 0:
            self.victoria_contra_enemigo()
            return
        self.turno_enemigo()

    def turno_enemigo(self):
        """Turno automático de la CPU (Fase 9)."""
        self._animar_ataque_enemigo()

    def _animar_ataque_enemigo(self):
        origen_x = self.lbl_avatar_enemigo.winfo_x() + 10
        origen_y = self.lbl_avatar_enemigo.winfo_y() + 20
        destino_x = self.lbl_avatar_heroe.winfo_x() + 20
        destino_y = self.lbl_avatar_heroe.winfo_y() + 20
        self._animar_arma_hacia_objetivo(
            "🪓",
            origen_x,
            origen_y,
            destino_x,
            destino_y,
            self._aplicar_ataque_enemigo,
        )

    def _aplicar_ataque_enemigo(self):
        daño = self.monstruo.atacar(self.heroe)
        if daño == 0:
            self.log_escribir(
                f"{self.monstruo.nombre} atacó, pero {self.heroe.nombre} resistió el golpe!"
            )
        else:
            self.log_escribir(
                f"{self.monstruo.nombre} atacó: {self.heroe.nombre} perdió {daño} HP."
            )
        self._animar_knockback(self.lbl_avatar_heroe, 20)
        self._animar_abanico(self.lbl_avatar_heroe.winfo_x() + 20, self.lbl_avatar_heroe.winfo_y() + 20, "#ff8a80")
        self.actualizar_graficos()

        if self.heroe.obtener_salud() <= 0:
            self.derrota()
            return
        self._fin_de_turno()

    def victoria_contra_enemigo(self):
        """El enemigo cae: aparece una nueva horda o termina la partida al llegar a la ronda 10."""
        self.hordas_superadas += 1
        self.log_escribir(f"💀 {self.monstruo.nombre} ha sido derrotado!")

        monedas_obtenidas = self.monstruo.otorgar_recompensa(self.heroe)
        self.log_escribir(f"🪙 {self.monstruo.nombre} te dio {monedas_obtenidas} monedas.")

        if self.monstruo.soltar_pocion(self.heroe):
            self._animar_pocion_obtenida()
            self.log_escribir(
                f"🧪 ¡{self.monstruo.nombre} soltó una poción! "
                f"Ahora tienes {self.heroe.obtener_cantidad_pociones()}"
            )

        self.actualizar_graficos()
        if self.hordas_superadas > 10:
            self._mostrar_victoria_final()
            return
        self._mostrar_menu_tienda()

    def _mostrar_menu_tienda(self):
        self.tienda_abierta = True
        self._bloquear_botones()
        self.log_escribir("🛒 Elige una mejora antes de continuar:")

        opciones = [
            "Comprar poción ($10)",
            "Mejorar arma ($15/$30/$60)",
            "Reparar armadura ($10)",
            "No comprar"
        ]
        ventana_tienda = tk.Toplevel(self.ventana)
        ventana_tienda.title("Tienda")
        ventana_tienda.geometry("420x320")
        ventana_tienda.configure(bg="#2f2f2f")
        ventana_tienda.transient(self.ventana)
        ventana_tienda.grab_set()

        tk.Label(
            ventana_tienda,
            text="🛡️ Armería del Sur",
            font=("Arial", 16, "bold"),
            fg="#ffd54f",
            bg="#2f2f2f",
        ).pack(pady=8)
        tk.Label(
            ventana_tienda,
            text="⚔️  🪓  🛡️",
            font=("Arial", 30),
            bg="#2f2f2f",
        ).pack(pady=2)
        tk.Label(
            ventana_tienda,
            text=f"Monedas actuales: {self.heroe.obtener_monedas()}",
            font=("Arial", 11, "bold"),
            fg="#ffffff",
            bg="#2f2f2f",
        ).pack(pady=4)
        tk.Label(
            ventana_tienda,
            text="¿Qué deseas hacer?",
            font=("Arial", 12, "bold"),
            fg="white",
            bg="#2f2f2f",
        ).pack(pady=6)

        def cerrar_con(opcion):
            ventana_tienda.destroy()
            if opcion == 0:
                self._comprar_pocion_desde_tienda()
            elif opcion == 1:
                self._mejorar_arma_desde_tienda()
            elif opcion == 2:
                self._reparar_armadura_desde_tienda()
            else:
                self._continuar_despues_de_tienda()

        puede_comprar_pocion = self.heroe.obtener_cantidad_pociones() < 3 and self.heroe.obtener_monedas() >= 10
        boton_pocion = tk.Button(
            ventana_tienda,
            text=opciones[0],
            width=35,
            command=lambda: cerrar_con(0),
            bg="#4caf50",
            fg="white",
            state="normal" if puede_comprar_pocion else "disabled"
        )
        boton_pocion.pack(pady=4)

        mejora_actual = 15 * (2 ** self.heroe.obtener_mejoras_arma())
        puede_mejorar_arma = self.heroe.obtener_mejoras_arma() < 3 and self.heroe.obtener_monedas() >= mejora_actual
        texto_mejora = f"Mejorar arma (Mejora {self.heroe.obtener_mejoras_arma() + 1}: ${mejora_actual})"
        boton_mejora = tk.Button(
            ventana_tienda,
            text=texto_mejora,
            width=35,
            command=lambda: cerrar_con(1),
            bg="#00adb5",
            fg="white",
            state="normal" if puede_mejorar_arma else "disabled"
        )
        boton_mejora.pack(pady=4)

        armadura = self.heroe.obtener_armadura()
        estado_armadura = "Sin armadura"
        if armadura is not None:
            estado_armadura = (
                f"Estado: {armadura.obtener_resistencia_actual()}/"
                f"{armadura.obtener_resistencia_maxima()}"
            )
        puede_reparar_armadura = (
            armadura is not None
            and self.heroe.obtener_monedas() >= 10
            and not armadura.esta_completa()
        )
        texto_reparar = f"Reparar armadura ($10) - {estado_armadura}"
        boton_reparar = tk.Button(
            ventana_tienda,
            text=texto_reparar,
            width=35,
            command=lambda: cerrar_con(2),
            bg="#ff9800",
            fg="white",
            state="normal" if puede_reparar_armadura else "disabled"
        )
        boton_reparar.pack(pady=4)

        tk.Button(
            ventana_tienda,
            text=opciones[3],
            width=35,
            command=lambda: cerrar_con(3),
            bg="#ff9800",
            fg="white",
        ).pack(pady=4)

    def _mostrar_victoria_final(self):
        self.juego_terminado = True
        self.tienda_abierta = False
        self._bloquear_botones()
        self.btn_reintentar.config(state="normal")
        self.log_escribir("🏆 ¡Victoria total! Has sobrevivido a las 10 rondas.")
        self.log_escribir("🎉 ¡Felicidades, eres digno de tu libertad!")

        ventana_victoria = tk.Toplevel(self.ventana)
        ventana_victoria.title("¡Victoria!")
        ventana_victoria.geometry("360x240")
        ventana_victoria.configure(bg="#1f2d3d")
        ventana_victoria.transient(self.ventana)
        ventana_victoria.grab_set()

        tk.Label(
            ventana_victoria,
            text="🏆",
            font=("Arial", 48),
            bg="#1f2d3d",
            fg="#ffd54f",
        ).pack(pady=(16, 6))
        tk.Label(
            ventana_victoria,
            text="¡Victoria!",
            font=("Arial", 18, "bold"),
            fg="white",
            bg="#1f2d3d",
        ).pack()
        tk.Label(
            ventana_victoria,
            text="Superaste la ronda 10\n¡Has ganado el juego!",
            font=("Arial", 12),
            fg="#e0f7fa",
            bg="#1f2d3d",
            justify="center",
        ).pack(pady=10)

        contenedor_botones = tk.Frame(ventana_victoria, bg="#1f2d3d")
        contenedor_botones.pack(pady=12)

        tk.Button(
            contenedor_botones,
            text="🔁 Reintentar",
            font=("Arial", 11, "bold"),
            bg="#4caf50",
            fg="white",
            command=lambda: [ventana_victoria.destroy(), self.reiniciar_partida()],
        ).pack(side="left", padx=8)
        tk.Button(
            contenedor_botones,
            text="✖ Cerrar",
            font=("Arial", 11, "bold"),
            bg="#ff5252",
            fg="white",
            command=lambda: [ventana_victoria.destroy(), self.ventana.destroy()],
        ).pack(side="left", padx=8)

    def _comprar_pocion_desde_tienda(self):
        if self.heroe.comprar_pocion():
            self.log_escribir("🧪 Compraste una poción.")
        else:
            self.log_escribir("⚠️ No puedes comprar una poción en este momento.")
        self.actualizar_graficos()
        self._continuar_despues_de_tienda()

    def _mejorar_arma_desde_tienda(self):
        if self.heroe.mejorar_arma():
            self.log_escribir(f"⚔️ Mejoraste tu arma. Ahora tiene +{self.heroe.obtener_mejoras_arma()*3} daño total.")
        else:
            self.log_escribir("⚠️ No puedes mejorar tu arma en este momento.")
        self.actualizar_graficos()
        self._continuar_despues_de_tienda()

    def _reparar_armadura_desde_tienda(self):
        if self.heroe.reparar_armadura():
            self.log_escribir("🛡️ Reparaste por completo tu armadura.")
        else:
            self.log_escribir("⚠️ No puedes reparar la armadura en este momento.")
        self.actualizar_graficos()
        self._continuar_despues_de_tienda()

    def _continuar_despues_de_tienda(self):
        self.tienda_abierta = False
        self.monstruo = self._crear_enemigo_aleatorio()
        self.log_escribir(f"⚔️ ¡Aparece un nuevo enemigo: {self.monstruo.nombre}!")
        self.actualizar_graficos()
        self._fin_de_turno()

    def derrota(self):
        self.juego_terminado = True
        self.log_escribir(f"☠️ {self.heroe.nombre} ha caído en combate...")
        self.btn_atacar.config(state="disabled")
        self.btn_curar.config(state="disabled")
        self.btn_reintentar.config(state="normal")
        self.log_escribir("🔁 Presiona REINTENTAR para volver a jugar.")
        messagebox.showinfo(
            "Derrota",
            f"Has sido derrotado.\nRondas superadas: {self.hordas_superadas}"
        )

    def reiniciar_partida(self):
        """Reinicia el estado del juego para comenzar una nueva partida."""
        self.heroe = Personaje(
            "Arturo",
            120,
            Arma("Espada Larga", 10, 20),
            Armadura("Cota de Malla", 3),
        )
        self.monstruo = self._crear_enemigo_aleatorio()
        self.hordas_superadas = 0
        self.juego_terminado = False
        self.animando = False

        self.txt_log.config(state="normal")
        self.txt_log.delete("1.0", tk.END)
        self.txt_log.config(state="disabled")
        self.tienda_abierta = False

        self.actualizar_graficos()
        self.log_escribir(f"⚔️ ¡Comienza una nueva batalla contra {self.monstruo.nombre}!")
        self.btn_reintentar.config(state="disabled")
        self.btn_atacar.config(state="normal")
        if self.heroe.obtener_cantidad_pociones() > 0:
            self.btn_curar.config(state="normal")
        else:
            self.btn_curar.config(state="disabled")

    # ============================================================
    #  AYUDANTES
    # ============================================================
    def _animar_arma_hacia_objetivo(self, texto, origen_x, origen_y, destino_x, destino_y, callback):
        """Mueve un arma visual hacia el objetivo con un efecto simple."""
        self.lbl_arma_animada.config(text=texto)
        self.lbl_arma_animada.place(x=origen_x, y=origen_y)
        self._animar_arma_paso(texto, origen_x, origen_y, destino_x, destino_y, 0, callback)

    def _animar_arma_paso(self, texto, origen_x, origen_y, destino_x, destino_y, paso, callback):
        if paso < 8:
            ratio = paso / 7
            x_actual = int(origen_x + (destino_x - origen_x) * ratio)
            y_actual = int(origen_y + (destino_y - origen_y) * ratio)
            self.lbl_arma_animada.place(x=x_actual, y=y_actual)
            self.ventana.after(20, lambda: self._animar_arma_paso(texto, origen_x, origen_y, destino_x, destino_y, paso + 1, callback))
        else:
            self.lbl_arma_animada.place_forget()
            callback()

    def _animar_knockback(self, avatar, desplazamiento):
        """Hace un pequeño retroceso del avatar y luego vuelve a su posición."""
        x_actual = avatar.winfo_x()
        avatar.place(x=x_actual + desplazamiento, y=self.Y_AVATAR)
        self.ventana.after(70, lambda: avatar.place(x=x_actual, y=self.Y_AVATAR))

    def _animar_abanico(self, x, y, color):
        """Genera un efecto de abanico sobre el objetivo."""
        offsets = [(-18, -8), (-8, -18), (8, -18), (18, -8), (18, 8), (8, 18), (-8, 18), (-18, 8)]
        for i, (dx, dy) in enumerate(offsets):
            lbl = tk.Label(self.escenario, text="✦", font=("Arial", 16, "bold"), fg=color, bg="#1b1b2f")
            lbl.place(x=x, y=y)
            self.ventana.after(i * 20, lambda l=lbl, dx=dx, dy=dy, paso=0: self._animar_chispa(l, x, y, dx, dy, paso))

    def _animar_chispa(self, label, x, y, dx, dy, paso):
        if paso < 6:
            nuevo_x = x + dx * (paso + 1) / 2
            nuevo_y = y + dy * (paso + 1) / 2
            label.place(x=nuevo_x, y=nuevo_y)
            self.ventana.after(20, lambda: self._animar_chispa(label, x, y, dx, dy, paso + 1))
        else:
            label.place_forget()
            label.destroy()

    def _animar_curacion(self):
        """Muestra cruces verdes flotando hacia el héroe."""
        x_base = self.lbl_avatar_heroe.winfo_x() + 20
        y_base = self.lbl_avatar_heroe.winfo_y() + 20
        for i in range(6):
            lbl = tk.Label(self.escenario, text="✚", font=("Arial", 16, "bold"), fg="#7CFC00", bg="#1b1b2f")
            lbl.place(x=x_base + i * 6, y=y_base)
            self.ventana.after(i * 35, lambda l=lbl: self._animar_cruz_curacion(l))

    def _animar_cruz_curacion(self, label):
        if label.winfo_exists():
            x_actual = label.winfo_x()
            y_actual = label.winfo_y() - 8
            label.place(x=x_actual, y=y_actual)
            if y_actual > self.lbl_avatar_heroe.winfo_y() - 40:
                self.ventana.after(20, lambda: self._animar_cruz_curacion(label))
            else:
                label.place_forget()
                label.destroy()

    def _animar_pocion_obtenida(self):
        """Muestra un +1 con movimiento vertical ascendente."""
        lbl = tk.Label(self.escenario, text="+1", font=("Arial", 18, "bold"), fg="#ffd54f", bg="#1b1b2f")
        lbl.place(x=self.lbl_avatar_heroe.winfo_x() + 20, y=self.lbl_avatar_heroe.winfo_y() + 90)
        self._animar_texto_subiendo(lbl, 0)

    def _animar_texto_subiendo(self, label, paso):
        if paso < 8 and label.winfo_exists():
            x_actual = label.winfo_x()
            y_actual = label.winfo_y() - 8
            label.place(x=x_actual, y=y_actual)
            self.ventana.after(25, lambda: self._animar_texto_subiendo(label, paso + 1))
        elif label.winfo_exists():
            label.place_forget()
            label.destroy()

    def _crear_enemigo_aleatorio(self):
        """Genera un OrcoTanque o un DuendeAsesino al azar (herencia)."""
        tipo = random.choice([OrcoTanque, DuendeAsesino, Troll])
        if tipo is OrcoTanque:
            nombre = random.choice(["Orco Gruñón", "Orco Bruto", "Gornak el Tanque"])
        elif tipo is DuendeAsesino:
            nombre = random.choice(["Duende Sombrío", "Pícaro Veloz", "Sombra Errante"])
        else:
            nombre = random.choice(["Troll de la Montaña", "Gigante de Hielo", "Dragón de Fuego"])
        return tipo(nombre)

    def _bloquear_botones(self):
        self.animando = True
        self.btn_atacar.config(state="disabled")
        self.btn_curar.config(state="disabled")

    def _fin_de_turno(self):
        """Reactiva los botones (respetando si quedan pociones)."""
        self.animando = False
        if self.juego_terminado or self.tienda_abierta:
            return
        self.btn_atacar.config(state="normal")
        # actualizar_graficos ya deja el botón de pociones en su estado correcto
        if self.heroe.obtener_cantidad_pociones() > 0:
            self.btn_curar.config(state="normal")

    # ============================================================
    #  ARRANQUE
    # ============================================================
    def iniciar(self):
        self.ventana.mainloop()
