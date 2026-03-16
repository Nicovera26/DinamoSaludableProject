from tkinter import Tk
from tkinter.ttk import Frame, Label, Entry, Button
from tkinter import messagebox
from UI import RegistroUsuario, InterfazCamara
from camara import Camara
from ejercicios import VentanaEjercicio
 
class LoginUsuario:
    def __init__(self, root, datos_usuario, login_exitoso):
        self.root = root
        self.datos = datos_usuario
        self.login_exitoso = login_exitoso 

        self.frame = Frame(root, padding=20, relief="ridge", borderwidth=2)
        self.frame.grid(padx=10, pady=10)

        Label(self.frame, text="Nombre:", font=("Arial", 12)).grid(row=0, column=0, pady=5)
        self.entry_nombre = Entry(self.frame, font=("Arial", 12))
        self.entry_nombre.grid(row=0, column=1, pady=5)
 
        Label(self.frame, text="Edad:", font=("Arial", 12)).grid(row=1, column=0, pady=5)
        self.entry_edad = Entry(self.frame, font=("Arial", 12))
        self.entry_edad.grid(row=1, column=1, pady=5)

        self.btn_login = Button(self.frame, text="Iniciar Sesión", command=self.validar_login)
        self.btn_login.grid(row=2, column=0, columnspan=2, pady=10)

    def validar_login(self):
        nombre = self.entry_nombre.get()
        edad = self.entry_edad.get()

        if nombre == self.datos.get("nombre") and edad.isdigit() and int(edad) == self.datos.get("edad"):
            messagebox.showinfo("Login Exitoso", "Bienvenido!")
            self.login_exitoso()
            self.frame.destroy()
        else:
            messagebox.showerror("Error", "Nombre o edad incorrectos")

class Controlador:
    def __init__(self, root):
        self.root = root
        self.root.title("Dinamo Saludable")
        self.camara = Camara()
        self.datos_usuario = None

        self.frame_registro = RegistroUsuario(root, self.despues_registro)
        self.frame_camara = InterfazCamara(root, self.camara)

        self.frame_registro.frame.grid(row=0, column=0, sticky="nsew")
        self.frame_camara.frame.grid(row=0, column=0, sticky="nsew")

        self.mostrar_registro()

    def mostrar_registro(self):
        self.frame_registro.frame.tkraise()

    def despues_registro(self, datos_usuario):
        self.datos_usuario = datos_usuario
        self.login = LoginUsuario(self.root, datos_usuario, self.mostrar_camara)
        self.login.frame.grid(row=0, column=0, sticky="nsew")
        self.login.frame.tkraise()
        self.frame_registro.frame.forget()

    def mostrar_camara(self):
        self.frame_camara.frame.tkraise()
        self.frame_camara.iniciar()
        self.ventana_ejercicio = VentanaEjercicio(self.root, "Pausa Activa", self.imagenes_tiempos)

    imagenes_tiempos = [
        ("ejercicio1.jpg", 20000),
        ("ejercicio2.jpg", 20000),
        ("ejercicio3.jpg", 20000),
        ("ejercicio4.jpg", 20000),
        ("ejercicio5.png", 20000),
    ]

if __name__ == "__main__":
    root = Tk()
    root.geometry("1200x1400")
    app = Controlador(root)
    root.mainloop()