class Cuentabancaria:
    
    def __init__(self, numero_cuenta, titular_cuenta):
        self.numero_cuenta = numero_cuenta
        self.titular_cuenta = titular_cuenta
        self.saldo = 0.0

    def depositar(self, cantidad):
        if cantidad <= 0:
            print(" La cantidad para depositar debe ser positiva")
            return False
        self.saldo += cantidad
        print(f" Se depositó {cantidad:.2f}. Nuevo saldo: {self.saldo:.2f}")
        return True

    def retirar(self, cantidad):
        if cantidad <= 0:
            print(" La cantidad debe ser positiva")
            return False
        if cantidad > self.saldo:
            print(" Fondos insuficientes")
            return False
        self.saldo -= cantidad
        print(f" Se retiraron {cantidad:.2f}. Nuevo saldo: {self.saldo:.2f}")
        return True

    def consultar_saldo(self):
        print(f" El saldo actual de {self.titular_cuenta} es: {self.saldo:.2f}")

    def transferir(self, cuenta_destino, cantidad):
        if cantidad <= 0:
            print(" La cantidad a transferir debe ser positiva")
            return False
        if self.retirar(cantidad):
            cuenta_destino.depositar(cantidad)
            print(f" Se transfirieron {cantidad:.2f} de {self.titular_cuenta} a {cuenta_destino.titular_cuenta}")
            return True
        return False

numero1 = input("Ingrese número de cuenta del usuario 1: ")
nombre1 = input("Ingrese nombre del titular 1: ")
cuenta1 = Cuentabancaria(numero1, nombre1)

numero2 = input("Ingrese número de cuenta del usuario 2: ")
nombre2 = input("Ingrese nombre del titular 2: ")
cuenta2 = Cuentabancaria(numero2, nombre2)

monto = float(input(f"Monto a depositar en la cuenta de {cuenta1.titular_cuenta}: "))
cuenta1.depositar(monto)

monto = float(input(f"Monto a depositar en la cuenta de {cuenta2.titular_cuenta}: "))
cuenta2.depositar(monto)

monto = float(input(f"Monto a retirar de la cuenta de {cuenta1.titular_cuenta}: "))
cuenta1.retirar(monto)

monto = float(input(f"Monto a transferir de {cuenta1.titular_cuenta} a {cuenta2.titular_cuenta}: "))
cuenta1.transferir(cuenta2, monto)

print("--- Saldos finales ---")
print(cuenta1.consultar_saldo())
print(cuenta2.consultar_saldo())