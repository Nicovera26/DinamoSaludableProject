class Empleado:
    
    nombre = ""
    cargo = ""
    salario_base = 0.0
    horas_extras = 0.0

    def __init__(self, nombre, cargo, salario_base):
        self.nombre = nombre
        self.cargo = cargo
        self.salario_base = salario_base
        
    def horas_extras_trabajadas(self, horas_extras):
        self.horas_extras = horas_extras
    
    def calcular_pago_extras(self):
        pago_hora_extra = self.horas_extras * (self.salario_base / 160) * 1.25
        return pago_hora_extra
    
    def calcular_salario_total(self):
        return self.salario_base + self.calcular_pago_extras()
    
    def reiniciar_horas_extras(self):
        self.horas_extras = 0
    
    def mostrar_recibo_pago(self):
        print("------------------------------------")
        print(f"Empleado: {self.nombre}")
        print(f"Cargo: {self.cargo}")
        print(f"Salario base: ${self.salario_base:,.2f}")
        print(f"Horas extras: {self.horas_extras}")
        print(f"Pago extras: ${self.calcular_pago_extras():,.2f}")
        print(f"Salario total: ${self.calcular_salario_total():,.2f}")
        print("------------------------------------")
        
#empleado1
nombre = input("Ingrese nombre empleado 1: ")
cargo = input("Ingrese cargo empleado 1: ")
salario_base = float(input("Ingrese su salario base del empleado 1: "))
empleado1 = Empleado(nombre, cargo, salario_base)
empleado1.horas_extras_trabajadas(1)
empleado1.mostrar_recibo_pago()

#empleado2
nombre = input("Ingrese nombre empleado 2: ")
cargo = input("Ingrese cargo empleado 2: ")
salario_base = float(input("Ingrese su salario base del empleado 2: "))
empleado1 = Empleado(nombre, cargo, salario_base)
empleado1.horas_extras_trabajadas(8)
empleado1.mostrar_recibo_pago()