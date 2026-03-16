from tkinter import messagebox
from tkinter.ttk import Frame, Label, Entry, Button
from PIL import Image, ImageTk
 
class RegistroUsuario:
    def __init__(self, root, registro_completo):
        self.root = root
        self.registro_completo = registro_completo

        self.frame = Frame(root, padding=20, relief="groove", borderwidth=2)
        self.frame.grid(padx=10, pady=10)

        Label(self.frame, text="Nombre:", font=("Arial", 12)).grid(row=0, column=0, sticky="e", pady=5, padx=5)
        self.entry_nombre = Entry(self.frame, font=("Arial", 12))
        self.entry_nombre.grid(row=0, column=1, pady=5, padx=5)

        Label(self.frame, text="Edad:", font=("Arial", 12)).grid(row=1, column=0, sticky="e", pady=5, padx=5)
        self.entry_edad = Entry(self.frame, font=("Arial", 12))
        self.entry_edad.grid(row=1, column=1, pady=5, padx=5)

        Label(self.frame, text="Altura (cm):", font=("Arial", 12)).grid(row=2, column=0, sticky="e", pady=5, padx=5)
        self.entry_altura = Entry(self.frame, font=("Arial", 12))
        self.entry_altura.grid(row=2, column=1, pady=5, padx=5)

        Label(self.frame, text="Peso (kg):", font=("Arial", 12)).grid(row=3, column=0, sticky="e", pady=5, padx=5)
        self.entry_peso = Entry(self.frame, font=("Arial", 12))
        self.entry_peso.grid(row=3, column=1, pady=5, padx=5)

        self.btn_aceptar = Button(self.frame, text="Aceptar", command=self.registrar)
        self.btn_aceptar.grid(row=4, column=0, columnspan=2, pady=10)

    def registrar(self):
        nombre = self.entry_nombre.get()
        edad = self.entry_edad.get()
        altura = self.entry_altura.get()
        peso = self.entry_peso.get()

        if not nombre.isalpha():
            messagebox.showerror("Error", "El nombre debe contener solo letras.")
            return

        if not edad.isdigit():
            messagebox.showerror("Error", "La edad debe ser un número entero.")
            return

        try:
            altura_float = float(altura)
        except ValueError:
            messagebox.showerror("Error", "La altura debe ser un número válido.")
            return

        try:
            peso_float = float(peso)
        except ValueError:
            messagebox.showerror("Error", "El peso debe ser un número válido.")
            return

        datos = {
            "nombre": nombre,
            "edad": int(edad),
            "altura": altura_float,
            "peso": peso_float
        }
        self.registro_completo(datos)
        self.frame.destroy()

class LoginUsuario:
    def __init__(self, root, datos_usuario, login_exitoso):
        self.root = root
        self.datos = datos_usuario
        self.login_exitoso = login_exitoso

        self.frame = Frame(root, padding=20, relief="groove", borderwidth=2)
        self.frame.grid(padx=10, pady=10)

        Label(self.frame, text="Nombre:", font=("Arial", 12)).grid(row=0, column=0, sticky="e", pady=5, padx=5)
        self.entry_nombre = Entry(self.frame, font=("Arial", 12))
        self.entry_nombre.grid(row=0, column=1, pady=5, padx=5)

        Label(self.frame, text="Edad:", font=("Arial", 12)).grid(row=1, column=0, sticky="e", pady=5, padx=5)
        self.entry_edad = Entry(self.frame, font=("Arial", 12))
        self.entry_edad.grid(row=1, column=1, pady=5, padx=5)

        self.btn_login = Button(self.frame, text="Iniciar Sesión", command=self.validar_login)
        self.btn_login.grid(row=2, column=0, columnspan=2, pady=10)

    def validar_login(self):
        nombre = self.entry_nombre.get()
        edad = self.entry_edad.get()

        if nombre == self.datos.get("nombre") and edad.isdigit() and int(edad) == self.datos.get("edad"):
            print(f"Login Exitoso: Bienvenido {nombre}")
            self.login_exitoso()
            self.frame.destroy()
        else:
            messagebox.showerror("Error", "Nombre incorrecto")

class InterfazCamara:
    def __init__(self, root, camara):
        self.root = root
        self.camara = camara

        self.frame = Frame(root)
        self.frame.grid(row=0, column=0, sticky="nsew")

        self.lblVideo = Label(self.frame)
        self.lblVideo.grid(column=0, row=0, columnspan=2)

        self.btnIniciar = Button(self.frame, text="Iniciar Cámara", width=45, command=self.iniciar)
        self.btnIniciar.grid(column=0, row=1, padx=5, pady=5)

        self.btnFinalizar = Button(self.frame, text="Detener Cámara", width=45, command=self.finalizar)
        self.btnFinalizar.grid(column=1, row=1, padx=5, pady=5)

        self._en_ejecucion = False

    def iniciar(self):
        self.camara.iniciar()
        self._en_ejecucion = True
        self._mostrar_video()

    def _mostrar_video(self):
        if self._en_ejecucion:
            frame = self.camara.get_frame()
            if frame is not None:
                im = Image.fromarray(frame)
                img = ImageTk.PhotoImage(image=im)
                self.lblVideo.configure(image=img)
                self.lblVideo.image = img
            self.lblVideo.after(10, self._mostrar_video)

    def finalizar(self):
        self._en_ejecucion = False
        self.camara.finalizar()
        self.lblVideo.configure(image="")
        self.lblVideo.image = "" 