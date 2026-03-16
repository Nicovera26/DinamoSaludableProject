#Ejercicio 1
class Estudiante:
    nombre = ""
    edad = 0
    carrera = ""
    promedio = 0.0

    def __init__(self, nom, edad_uu, carrera_ee, prom):
        self.nombre = nom
        self.edad = int(edad_uu)
        self.carrera = carrera_ee
        self.promedio = float(prom)

    def imprimir(self):
        print("nombre: ", self.nombre)
        print("edad: ", self.edad)
        print("carrera: ", self.carrera)
        print("promedio: ", self.promedio)


# Persona número 1
nombre = input("Ingrese el nombre de la persona No1: ")
edad = input("Ingrese la edad de la persona No1: ")
carrera = input("Ingrese la carrera de la persona No1: ")
promedio = input("Ingrese el promedio de la persona No1: ")
persona1 = Estudiante(nombre, edad, carrera, promedio)
persona1.imprimir()

# Persona número 2
nombre = input("Ingrese el nombre de la persona No2: ")
edad = input("Ingrese la edad de la persona No2: ")
carrera = input("Ingrese la carrera de la persona No2: ")
promedio = input("Ingrese el promedio de la persona No2: ")
persona2 = Estudiante(nombre, edad, carrera, promedio)
persona2.imprimir()

# Persona número 3
nombre = input("Ingrese el nombre de la persona No3: ")
edad = input("Ingrese la edad de la persona No3: ")
carrera = input("Ingrese la carrera de la persona No3: ")
promedio = input("Ingrese el promedio de la persona No3: ")
persona3 = Estudiante(nombre, edad, carrera, promedio)
persona3.imprimir()

#Ejercicio 3
class Cuentabancaria:

    def __init__(self, numero_cuenta, titular_cuenta):
        self.numero_cuenta = numero_cuenta
        self.titular_cuenta = titular_cuenta
        self.saldo = 0
    def depositar(self, cantidad):
        def depositar(self, cantidad):
            if cantidad > 0:
                self.saldo += cantidad
                print(f" Se depositó {cantidad}. Nuevo saldo: {self.saldo}")
            else:
                print(" La cantidad para depositar debe ser positiva")
    def retirar(self, cantidad):
        if cantidad <0:
            print("La cantidad debe ser postiviva")
        elif cantidad > self.saldo:
            print("Fondos insuficientes")
        else:
            self.saldo -= cantidad
            print(f"Se retiraron {cantidad}. Nuevo saldo: {self.saldo}")
    def consultar_saldo(self):
        print("El saldo actual es {self.saldo}")
    def transfer(self, cuenta_destino, cantidad):
        if cantidad < 0:
            print("La cantidad debe ser postiviva")
        elif cantidad > self.saldo:
            print("La cantidad debe ser postiviva")
        else:
            self.saldo -= cantidad
            cuenta_destino.saldo += cantidad
            print(f"Se transfirieron {cantidad}. de {self.titular_cuenta}. a {cuenta_destino}.")
            print(f"El saldo actual es {self.saldo}")
            print(f"Saldo actual de {cuenta_destino.titular}: ${cuenta_destino.saldo}")
#Ejercicio 4

class Producto:
    nombre = ""
    precio = 0.0
    stock = 0
    codigo = ""
def __init__(self, nombre, precio, stock, codigo):
    self.nombre = nombre
    self.precio = float(precio)
    self.stock = int(stock)
    self.codigo = codigo
def vender(self, cantidad):
    if cantidad < 0:
        print("La cantidad debe ser postiviva")
    elif cantidad > self.stock:
        print(" No hay suficiente stock")
    else:
        self.stock -= cantidad
        print(f"Se vendieron {cantidad} unidades. de {self.nombre}. Stock actual de {self.stock}")
def reabastecer(self, cantidad):
    if cantidad > 0:
        print(f" Se reabastecieron {cantidad} unidades. Stock actual es {self.stock}")
def aplicar_descuento(self, porcentaje):
    if 0 <= porcentaje < 100:
        descuento = self.precio * (porcentaje / 100)
        self.precio -= descuento
        print(f" Se aplico un {porcentaje} % de descuento. El nuevo precio es {self.precio:.2f}")
    else:
        print(" El porcentaje debe estar entre 0 y 100")
def calcular_valor_inventario(self):
    valor = self.precio * self.stock
    return valor
def mostrar_producto(self):
    print(f"📦 Producto: {self.nombre}")
    print(f"💲 Precio: {self.precio:.2f}")
    print(f"📦 Stock: {self.stock}")
    print(f"🆔 Código: {self.codigo}")