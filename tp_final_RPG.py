import random
import tkinter
from tkinter import ttk
from tkinter import messagebox


class Arma:
    def __init__(self, nombre, daño_minimo, daño_maximo):
        self.nombre = nombre
        self.daño_minimo = daño_minimo
        self.daño_maximo = daño_maximo

    def __str__(self):
        return self.nombre + " (" + str(self.daño_minimo) + "-" + str(self.daño_maximo) + ")"

    def calcular_daño(self):
        return random.randint(self.daño_minimo, self.daño_maximo)


class Personaje:
    def __init__(self, nombre, salud, arma):
        self.nombre = nombre
        self.salud_actual = salud
        self.salud_maxima = salud
        self.arma_equipada = arma
        self.pociones = 3

    def obtener_salud_actual(self):
        return self.salud_actual

    def obtener_salud_maxima(self):
        return self.salud_maxima

    def obtener_arma_str(self):
        return str(self.arma_equipada)

    def obtener_cantidad_pociones(self):
        return self.pociones

    def esta_vivo(self):
        if self.salud_actual > 0:
            return True
        else:
            return False

    def recibir_daño(self, cantidad):
        print(self.nombre + " recibe " + str(cantidad) + " de daño") #debug
        self.salud_actual = self.salud_actual - cantidad
        if self.salud_actual < 0:
            self.salud_actual = 0

    def atacar(self, enemigo):
        daño = self.arma_equipada.calcular_daño()
        print(self.nombre + " va a atacar causando " + str(daño)) #debug
        resultado = enemigo.recibir_daño(daño)
        return daño, resultado

    def __add__(self, cantidad_curacion):
        if self.pociones <= 0:
            return 0
        self.pociones = self.pociones - 1
        vida_anterior = self.salud_actual
        self.salud_actual = self.salud_actual + cantidad_curacion
        if self.salud_actual > self.salud_maxima:
            self.salud_actual = self.salud_maxima
        return self.salud_actual - vida_anterior


class EnemigoBase(Personaje):
    pass


class BrianVillero(EnemigoBase):
    def __init__(self, nombre):
        super().__init__(nombre, 100, Arma("Botella de Vidrio", 8, 18))


class KevinBolichero(EnemigoBase):
    def __init__(self, nombre):
        super().__init__(nombre, 70, Arma("Chapa Filosa", 12, 22))

    def recibir_daño(self, cantidad):
        if random.randint(1, 100) <= 30:
            print("El Kevin esquivo el ataque") #debug
            return "esquivo"
        super().recibir_daño(cantidad)
        return "golpe"


class GordoLinux(EnemigoBase):
    def __init__(self, nombre):
        super().__init__(nombre, 200, Arma("Teclado Mecánico", 10, 30))

    def recibir_daño(self, cantidad):
        if random.randint(1, 100) <= 15:
            print("Gordo Linux esquivo el ataque") #debug
            return "esquivo"
        super().recibir_daño(cantidad)
        return "golpe"


class JuegoRPG:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("El Reencuentro del Mate Dorado - Parte 3")
        self.ventana.geometry("850x650")
        self.ventana.configure(bg="#1a1a2e")

        self.horda = 1
        self.heroe = Personaje("Paco", 120, Arma("Mate de Quebracho", 14, 24))
        self.monstruo = self.generar_enemigo()
        self.jefe_aparecio = False

        print("Personaje creado: " + self.heroe.nombre) #debug
        print("Enemigo inicial: " + self.monstruo.nombre) #debug

        # ESCENARIO DE COMBATE
        self.canvas_combate = tkinter.Frame(ventana, bg="#2d1b00", width=710, height=280, bd=3, relief="sunken")
        self.canvas_combate.pack(pady=20, padx=20)
        self.canvas_combate.pack_propagate(False)

        # posiciones de los personajes en el escenario
        self.x_origen_heroe = 40
        self.x_origen_monstruo = 480
        self.y_personajes = 30

        # creo la label del heroe
        self.lbl_avatar_heroe = tkinter.Label(self.canvas_combate, bg="#2d1b00", text="🧉\nPaco", font=("Arial", 36), fg="white")
        self.lbl_avatar_heroe.place(x=self.x_origen_heroe, y=self.y_personajes)

        # label con el arma del heroe
        self.lbl_arma_heroe = tkinter.Label(self.canvas_combate, bg="#2d1b00", text="Mate de Quebracho", font=("Arial", 9), fg="#d4a574")
        self.lbl_arma_heroe.place(x=20, y=180)

        # creo la label del monstruo
        self.lbl_avatar_monstruo = tkinter.Label(self.canvas_combate, bg="#2d1b00", font=("Arial", 36), fg="white")
        self.lbl_avatar_monstruo.place(x=self.x_origen_monstruo, y=self.y_personajes)
        self.actualizar_avatar_monstruo()

        # FRAME DE ESTADISTICAS (barras de vida, labels)
        self.frame_stats = tkinter.Frame(ventana, bg="#1a1a2e")
        self.frame_stats.pack(fill="x", padx=20)

        # estadisticas del heroe
        self.frame_heroe_stats = tkinter.Frame(self.frame_stats, bg="#1a1a2e")
        self.frame_heroe_stats.pack(side=tkinter.LEFT, padx=20)
        self.lbl_nombre_heroe = tkinter.Label(self.frame_heroe_stats, text=self.heroe.nombre, font=("Arial", 12, "bold"), bg="#1a1a2e", fg="#00ff88")
        self.lbl_nombre_heroe.pack(anchor="w")
        self.lbl_vida_heroe = tkinter.Label(self.frame_heroe_stats, text="", font=("Arial", 10), bg="#1a1a2e", fg="white")
        self.lbl_vida_heroe.pack(anchor="w")
        self.barra_heroe = ttk.Progressbar(self.frame_heroe_stats, orient="horizontal", length=250, mode="determinate")
        self.barra_heroe.pack(pady=2)

        # estadisticas del enemigo
        self.frame_enemigo_stats = tkinter.Frame(self.frame_stats, bg="#1a1a2e")
        self.frame_enemigo_stats.pack(side=tkinter.RIGHT, padx=20)
        self.lbl_nombre_enemigo = tkinter.Label(self.frame_enemigo_stats, text="", font=("Arial", 12, "bold"), bg="#1a1a2e", fg="#ff5555")
        self.lbl_nombre_enemigo.pack(anchor="e")
        self.lbl_vida_enemigo = tkinter.Label(self.frame_enemigo_stats, text="", font=("Arial", 10), bg="#1a1a2e", fg="white")
        self.lbl_vida_enemigo.pack(anchor="e")
        self.barra_monstruo = ttk.Progressbar(self.frame_enemigo_stats, orient="horizontal", length=250, mode="determinate")
        self.barra_monstruo.pack(pady=2)

        # BOTONES
        self.frame_botones = tkinter.Frame(ventana, bg="#1a1a2e")
        self.frame_botones.pack(pady=10)

        self.btn_atacar = tkinter.Button(self.frame_botones, text="ATACAR", font=("Arial", 11, "bold"), bg="#ff5555", fg="white", width=12, command=self.comenzar_secuencia_ataque)
        self.btn_atacar.pack(side=tkinter.LEFT, padx=10)

        self.btn_curar = tkinter.Button(self.frame_botones, text="CURARSE (3)", font=("Arial", 11, "bold"), bg="#55aa55", fg="white", width=14, command=self.click_curar)
        self.btn_curar.pack(side=tkinter.LEFT, padx=10)

        # label de horda
        self.lbl_horda = tkinter.Label(ventana, text="Horda " + str(self.horda), font=("Arial", 10), bg="#1a1a2e", fg="yellow")
        self.lbl_horda.pack()

        # HISTORIAL
        self.frame_log = tkinter.LabelFrame(ventana, text=" HISTORIAL DE ACCIONES ", bg="#1a1a2e", fg="white", font=("Arial", 9))
        self.frame_log.pack(padx=20, pady=10, fill="both", expand=True)
        self.txt_log = tkinter.Text(self.frame_log, bg="black", fg="#00ff00", font=("Consolas", 10), state="disabled", height=6)
        self.txt_log.pack(fill="both", expand=True, padx=5, pady=5)

        # actualizo todo y empieza el juego
        self.actualizar_graficos()
        self.log_escribir("Comienza la Leyenda del Mate Dorado!")
        self.log_escribir("Paco se enfrenta a " + self.monstruo.nombre + " (Horda " + str(self.horda) + ")")

    def generar_enemigo(self):
        print("generando enemigo para horda " + str(self.horda)) #debug
        if self.horda >= 5 and not self.jefe_aparecio:
            self.jefe_aparecio = True
            print("APARECE EL JEFE FINAL: GORDO LINUX") #debug
            return GordoLinux("Gordo Linux")
        if random.randint(1, 2) == 1:
            print("sale el brian") #debug
            return BrianVillero("El Brian")
        else:
            print("sale el kevin") #debug
            return KevinBolichero("El Kevin")

    def actualizar_avatar_monstruo(self):
        # esto checkea que tipo de enemigo es y le pone el emoji correspondiente
        if type(self.monstruo).__name__ == "GordoLinux":
            self.lbl_avatar_monstruo.config(text="👨‍💻\n" + self.monstruo.nombre)
        elif type(self.monstruo).__name__ == "BrianVillero":
            self.lbl_avatar_monstruo.config(text="🗣️\n" + self.monstruo.nombre)
        elif type(self.monstruo).__name__ == "KevinBolichero":
            self.lbl_avatar_monstruo.config(text="🔥\n" + self.monstruo.nombre)
        else:
            self.lbl_avatar_monstruo.config(text="👤\n" + self.monstruo.nombre)

    def formatear_vida(self, personaje):
        vida_actual = personaje.obtener_salud_actual()
        vida_maxima = personaje.obtener_salud_maxima()
        arma_texto = personaje.obtener_arma_str()
        texto_final = "Vida: " + str(vida_actual) + "/" + str(vida_maxima) + " | " + arma_texto
        return texto_final

    def actualizar_graficos(self):
        # actualizo textos
        self.lbl_vida_heroe.config(text=self.formatear_vida(self.heroe))
        self.lbl_nombre_enemigo.config(text=self.monstruo.nombre)
        self.lbl_vida_enemigo.config(text=self.formatear_vida(self.monstruo))

        # calculo porcentajes para las barras de vida
        hp_h = self.heroe.obtener_salud_actual()
        max_h = self.heroe.obtener_salud_maxima()
        porcentaje_h = (hp_h / max_h) * 100
        self.barra_heroe["value"] = porcentaje_h

        hp_m = self.monstruo.obtener_salud_actual()
        max_m = self.monstruo.obtener_salud_maxima()
        porcentaje_m = (hp_m / max_m) * 100
        self.barra_monstruo["value"] = porcentaje_m

        print("vida heroe: " + str(hp_h) + "/" + str(max_h)) #debug
        print("vida monstruo: " + str(hp_m) + "/" + str(max_m)) #debug

    def log_escribir(self, mensaje):
        self.txt_log.configure(state="normal")
        self.txt_log.insert(tkinter.END, mensaje + "\n")
        self.txt_log.see(tkinter.END)
        self.txt_log.configure(state="disabled")

    def comenzar_secuencia_ataque(self):
        print("comienza secuencia de ataque") #debug
        self.btn_atacar.config(state="disabled")
        self.btn_curar.config(state="disabled")
        self.animar_avance_heroe(self.x_origen_heroe)

    def animar_avance_heroe(self, x_actual):
        X_DESTINO_GOLPE = 380
        if x_actual < X_DESTINO_GOLPE:
            x_actual = x_actual + 20
            self.lbl_avatar_heroe.place(x=x_actual)
            self.ventana.after(15, lambda: self.animar_avance_heroe(x_actual))
        else:
            self.ejecutar_golpe_heroe(X_DESTINO_GOLPE)

    def ejecutar_golpe_heroe(self, x_actual):
        print("ejecutando golpe del heroe") #debug
        daño, resultado = self.heroe.atacar(self.monstruo)
        if resultado == "esquivo":
            self.log_escribir(self.monstruo.nombre + " hizo una pirueta y esquiv\u00f3 el golpe!")
        else:
            self.log_escribir(self.heroe.nombre + " atac\u00f3 a " + self.monstruo.nombre + " por " + str(daño) + " de da\u00f1o.")
        self.actualizar_graficos()
        self.ventana.after(300, lambda: self.animar_regreso_heroe(x_actual))

    def animar_regreso_heroe(self, x_actual):
        if x_actual > self.x_origen_heroe:
            x_actual = x_actual - 15
            self.lbl_avatar_heroe.place(x=x_actual)
            self.ventana.after(15, lambda: self.animar_regreso_heroe(x_actual))
        else:
            self.lbl_avatar_heroe.place(x=self.x_origen_heroe)
            if not self.monstruo.esta_vivo():
                self.log_escribir(self.monstruo.nombre + " fue derrotado!")
                print("enemigo derrotado, pasando a siguiente horda") #debug
                self.ventana.after(500, self.siguiente_horda)
            else:
                self.ventana.after(400, self.contraataque_enemigo)

    def contraataque_enemigo(self):
        print("contraataque del enemigo") #debug
        self.animar_avance_monstruo(self.x_origen_monstruo)

    def animar_avance_monstruo(self, x_actual):
        X_DESTINO_GOLPE_M = 180
        if x_actual > X_DESTINO_GOLPE_M:
            x_actual = x_actual - 20
            self.lbl_avatar_monstruo.place(x=x_actual)
            self.ventana.after(15, lambda: self.animar_avance_monstruo(x_actual))
        else:
            daño, resultado = self.monstruo.atacar(self.heroe)
            self.log_escribir(self.monstruo.nombre + " contraatac\u00f3 a " + self.heroe.nombre + " por " + str(daño) + " de da\u00f1o.")
            self.actualizar_graficos()
            self.ventana.after(300, lambda: self.animar_regreso_monstruo(X_DESTINO_GOLPE_M))

    def animar_regreso_monstruo(self, x_actual):
        if x_actual < self.x_origen_monstruo:
            x_actual = x_actual + 15
            self.lbl_avatar_monstruo.place(x=x_actual)
            self.ventana.after(15, lambda: self.animar_regreso_monstruo(x_actual))
        else:
            self.lbl_avatar_monstruo.place(x=self.x_origen_monstruo)
            if not self.heroe.esta_vivo():
                self.log_escribir("Paco cay\u00f3 en combate...")
                print("el heroe murio :(") #debug
                messagebox.showerror("Derrota", "Paco cay\u00f3 en batalla.\nLos villanos del Conurbano se quedaron con el Mate Dorado.\nHordas sobrevividas: " + str(self.horda))
                self.ventana.quit()
            else:
                self.btn_atacar.config(state="normal")
                self.btn_curar.config(state="normal")

    def click_curar(self):
        print("click en curar") #debug
        if self.heroe.obtener_cantidad_pociones() <= 0:
            return
        curacion = self.heroe + 25
        if curacion > 0:
            self.log_escribir(self.heroe.nombre + " tom\u00f3 un mate curativo y recuper\u00f3 " + str(curacion) + " de vida.")
        else:
            self.log_escribir("Paco ya no tiene pociones!")
        self.actualizar_graficos()
        if self.heroe.obtener_cantidad_pociones() == 0:
            self.btn_curar.config(state="disabled", text="SIN POCIONES")
        else:
            self.btn_curar.config(text="CURARSE (" + str(self.heroe.obtener_cantidad_pociones()) + ")")

    def siguiente_horda(self):
        print("siguiente horda") #debug
        if self.jefe_aparecio and type(self.monstruo).__name__ == "GordoLinux":
            self.log_escribir("PACO DERROTO AL GORDO LINUX Y RECUPERO EL MATE DORADO!")
            print("VICTORIA FINAL") #debug
            messagebox.showinfo("Victoria", "Paco recuper\u00f3 el Mate Dorado!\nEl Conurbano Encantado est\u00e1 a salvo.")
            self.ventana.quit()
            return
        self.horda = self.horda + 1
        self.lbl_horda.config(text="Horda " + str(self.horda))
        self.monstruo = self.generar_enemigo()
        self.actualizar_avatar_monstruo()
        self.actualizar_graficos()
        self.log_escribir("Aparece " + self.monstruo.nombre + " (Horda " + str(self.horda) + ")")
        self.btn_atacar.config(state="normal")
        if self.heroe.obtener_cantidad_pociones() > 0:
            self.btn_curar.config(state="normal", text="CURARSE (" + str(self.heroe.obtener_cantidad_pociones()) + ")")


if __name__ == "__main__":
    print("iniciando el juego...") #debug
    root = tkinter.Tk()
    app = JuegoRPG(root)
    root.mainloop()
    print("juego terminado") #debug
