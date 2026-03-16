import os
from tkinter import Toplevel, Label, Button
from PIL import Image, ImageTk
 
class VentanaEjercicio:
    def __init__(self, root, nombre_ejercicio, imagenes_tiempos):
        self.top = Toplevel(root)
        self.top.title(f"Ejercicio: {nombre_ejercicio}")
        self.top.geometry("400x420") 

        self.lblNombre = Label(self.top, text=nombre_ejercicio, font=("Arial", 16))
        self.lblNombre.pack(pady=10)

        self.imagenes_tiempos = imagenes_tiempos
        self.indice_imagen = 0

        self.lblImagen = Label(self.top)
        self.lblImagen.pack(pady=5)

        self.lblDescripcion = Label(self.top, text="", font=("Arial", 12), wraplength=350, justify="center")
        self.lblDescripcion.pack(pady=(5,10))

        self.lblTiempo = Label(self.top, text="", font=("Arial", 12))
        self.lblTiempo.pack(pady=(0,10))

        self.btnPausar = Button(self.top, text="Pausar", command=self.pausar)
        self.btnPausar.pack(side="left", padx=20, pady=10)

        self.btnContinuar = Button(self.top, text="Continuar", command=self.continuar)
        self.btnContinuar.pack(side="right", padx=20, pady=10)

        self.dir_actual = os.path.dirname(os.path.abspath(__file__))

        self.pausado = False
        self.tiempo_restante_ms = 0
        self.tiempo_total_ms = 0
        self.after_id = None

        self.mostrar_imagen_actual()
        self.iniciar_timers()

    def mostrar_imagen_actual(self):
        imagen_nombre, duracion = self.imagenes_tiempos[self.indice_imagen]
        ruta_imagen = os.path.join(self.dir_actual, "imagenes", imagen_nombre)

        img_pil = Image.open(ruta_imagen)
        img_pil = img_pil.resize((200, 150))
        self.img_tk = ImageTk.PhotoImage(img_pil)

        self.lblImagen.config(image=self.img_tk)
        self.lblImagen.image = self.img_tk

        self.lblDescripcion.config(text=f"Ejercicios a realizar {imagen_nombre}")

        self.tiempo_total_ms = duracion
        self.tiempo_restante_ms = duracion
        self.actualizar_tiempo_label()

    def iniciar_timers(self):
        if self.after_id:
            self.top.after_cancel(self.after_id)
        if not self.pausado:
            self.after_id = self.top.after(self.tiempo_restante_ms, self.avanzar_imagen)
            
            def countdown(remaining_ms):
                if self.pausado:
                    return
                segundos = remaining_ms // 1000
                self.lblTiempo.config(text=f"Tiempo restante: {segundos} s")
                if remaining_ms > 0:
                    self.after_id = self.top.after(1000, lambda: countdown(remaining_ms - 1000))
            countdown(self.tiempo_restante_ms)
        else:
            self.after_id = self.top.after(500, self.iniciar_timers)

    def avanzar_imagen(self):
        self.indice_imagen = (self.indice_imagen + 1) % len(self.imagenes_tiempos)
        self.mostrar_imagen_actual()
        self.iniciar_timers()

    def actualizar_tiempo_label(self):
        segundos = self.tiempo_restante_ms // 1000
        self.lblTiempo.config(text=f"Tiempo restante: {segundos} s")

    def pausar(self):
        self.pausado = True
        if self.after_id:
            self.top.after_cancel(self.after_id)
            self.after_id = None

    def continuar(self):
        if self.pausado:
            self.pausado = False
            self.iniciar_timers() 