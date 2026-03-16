class Cuentabancaria:

    def __init__(self, numero_cuenta, titular_cuenta):
        self.numero_cuenta = numero_cuenta
        self.titular_cuenta = titular_cuenta
        self.saldo = 0
 
 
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
        print(f"El saldo actual es {self.saldo}")
        
    def transfer(self, cuenta_destino, cantidad):
        cuenta_destino = ""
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
            
#Usuario 1
numero_cuenta = input("Ingrese el numero de la cuenta bancaria: ")
titular_cuenta = input("Ingrese el titular de la cuenta bancaria: ")
cantidad = float(input("Ingrese el saldo a depositar de la cuenta bancaria: "))
cuenta1 = Cuentabancaria(numero_cuenta, titular_cuenta)
cuenta1.depositar(cantidad)
cuenta1.retirar(cantidad)
cuenta1.consultar_saldo()