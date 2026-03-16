from basico import Basico

class Estandar(Basico):
    def __init__(self):
        super().__init__()
        self.nombre = "Plan Estándar"
        self.minutos = 500
        self.datos = 10
        self.precio = 60000