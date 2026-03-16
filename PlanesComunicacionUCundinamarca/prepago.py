from plan import Plan

class Prepago(Plan):
    
    saldo = 0
    minutos = 0
    datos = 0
    
    def __init__(self, saldo, minutos, datos):
        super().__init__("Prepago")
        self.saldo = saldo
        self.minutos = minutos
        self.datos = datos

    def imprimir_informacion(self):
        print(f"--- {self.tipo} ---")
        print(f"Saldo disponible: {self.saldo}")
        print(f"Minutos disponibles: {self.minutos}")
        print(f"Datos disponibles: {self.datos} GB")