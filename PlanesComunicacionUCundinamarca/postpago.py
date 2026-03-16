from plan import Plan

class Postpago(Plan):
    def __init__(self, nombre, minutos, datos, precio):
        super().__init__("Postpago")
        self.nombre = nombre
        self.minutos = minutos
        self.datos = datos
        self.precio = precio

    def imprimir_informacion(self):
        print(f"--- {self.nombre} ({self.tipo}) ---")
        print(f"Minutos: {self.minutos}")
        print(f"Datos: {self.datos} GB")
        print(f"Precio: ${self.precio}")