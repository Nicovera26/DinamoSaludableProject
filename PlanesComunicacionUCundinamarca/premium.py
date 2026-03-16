from estandar import Estandar

class Premium(Estandar):
    def __init__(self):
        super().__init__()
        self.nombre = "Plan Premium"
        self.minutos = 1000
        self.datos = 30
        self.precio = 120000