class Plan:
    def __init__(self, nombre, precio, minutos, datos):
        self.nombre = " "
        self.precio = 0.0
        self.minutos = 0
        self.datos = 0

plan_basico = Plan("Basico", 20.000, 500, 12)
plan_estandar = Plan("Estandar", 50.000, 1000, 60)
plan_premium = Plan ("Premium", 80.000, 4000, 100)