class Plan:
    def __init__(self, tipo):
        self.tipo = tipo

    def imprimir_informacion(self):
        print(f"Tipo de plan: {self.tipo}")