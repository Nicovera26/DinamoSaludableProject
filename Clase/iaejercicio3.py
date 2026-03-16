class Cuentabancaria:
    
    numero_cuenta = ""
    titular_cuenta = ""
    saldo = 0.0

    def __init__(self, numero_cuenta, titular_cuenta):
        
        self.numero_cuenta = numero_cuenta
        self.titular_cuenta = titular_cuenta
        
    def depositar(self, cantidad_depositar):
        if cantidad_depositar > 0:
            self.saldo += cantidad_depositar
            print(f" Se depositó {cantidad_depositar}. Nuevo saldo: {self.saldo}")
        else:
            print(" La cantidad para depositar debe ser positiva")
            
    def retirar(self, cantidad_retirar):
        if cantidad_retirar <0:
            print("La cantidad debe ser postiviva")
        elif self.saldo - cantidad_retirar < 0:
            print(f"Se retiraron {cantidad_retirar}. Nuevo saldo: {self.saldo}")
        else:
            cantidad_retirar > self.saldo
            print("Fondos insuficientes")
            
    def consultar_saldo(self):
        print(f"El saldo actual es {self.saldo}")
        
    def transferir(self, cuenta_destino, cantidad_transferir):
        if cantidad_transferir < 0:
            print("La cantidad debe ser positiva")
        elif cantidad_transferir > self.saldo:
            print("Fondos insuficientes")
        else:
            self.saldo -= cantidad_transferir
            cuenta_destino.saldo += cantidad_transferir
            print(f"Se transfirieron {cantidad_transferir} de {self.titular_cuenta} a {cuenta_destino.titular_cuenta}.")
            print(f"El saldo actual es {self.saldo}")
            print(f"Saldo actual de {cuenta_destino.titular_cuenta}: ${cuenta_destino.saldo}")
#Usuario 1
numero_cuenta = input("Ingrese el numero de la cuenta bancaria: ")
titular_cuenta = input("Ingrese el titular de la cuenta bancaria: ")
cantidad_depositar = float(input("Ingrese el saldo a depositar de la cuenta bancaria: "))
cuenta1 = Cuentabancaria(numero_cuenta, titular_cuenta)
cuenta1.depositar(cantidad_depositar)


numero_cuenta_destino = input("Ingrese el numero de la cuenta bancaria destinada: ")
titular_cuenta_destino = input("Ingrese el titular de la cuenta bancaria destinada: ")
cuenta_destino = Cuentabancaria(numero_cuenta_destino, titular_cuenta_destino)

cantidad_transferir = float(input("Ingrese la cantidad a transferir: "))
cuenta1.transferir(cuenta_destino, cantidad_transferir)