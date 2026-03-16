from tkinter import *
from tkinter.ttk import *
from PIL import Image, ImageTk
import cv2

cap = None
root = Tk()

def visualizar():
    global cap
    if cap is not None:
        ret, frame = cap.read()
        if ret:
            frame = cv2.resize(frame, (640, int(frame.shape[0] * (640 / frame.shape[1]))))
            frame = cv2.flip(frame, 1)

            btnPausar = Button(root, text="Pausar", width=15)
            btnPausar.grid(row=6, column=0, pady=10)

            btnReiniciar = Button(root, text="Reiniciar", width=15)
            btnReiniciar.grid(row=6, column=1, pady=10)

            im = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
            img = ImageTk.PhotoImage(image=im)

            lblVideo.configure(image=img)
            lblVideo.image = img
            lblVideo.after(10, visualizar)
        else:
            lblVideo.image = ""
            cap.release()

def iniciar():
    global cap
    cap = cv2.VideoCapture(0, cv2.CAP_ANY)
    visualizar()

def finalizar():
    global cap
    if cap is not None:
        cap.release()
        cap = None
        lblVideo.configure(image="")
        lblVideo.image = ""

# Botones para iniciar y finalizar
btnIniciar = Button(root, text="Iniciar el proceso", width=45, command=iniciar)
btnIniciar.grid(column=0, row=0, padx=5, pady=5)

btnFinalizar = Button(root, text="Finalizar el proceso", width=45, command=finalizar)
btnFinalizar.grid(column=1, row=0, padx=5, pady=5)

# Área de video
lblVideo = Label(root)
lblVideo.grid(column=0, row=2, columnspan=2)

# Aquí podrías agregar widgets adicionales para las pausas activas,
# alertas, registros, estadísticas y minijuegos como plantea el proyecto.

root.mainloop()