from Factura import Factura
from Movimiento import movimiento


class Cliente:
    def __init__(self, nombre, numero, plan, identificacion, tipo_cliente, saldo, transacciones, minutos, datos):
        self.nombre = " "
        self.numero_telefono = 0
        self.plan = None
        self.identifiacion = 0
        self.tipo_cliente = " "
        self.saldo = 0
        self.transacciones = []
        self.minutos = 0
        self.datos = 0
        self.facturas = []

    def recargar(self, cantidad, fecha):
        if cantidad <= 0:
            print("La cantidad debe ser mayor que 0")
            return False
        self.saldo += cantidad
        print(f"Transacción exitosa: Se depositó {cantidad:.2f}. Nuevo saldo: {self.saldo:.2f}")

        self.registrar_movimiento("Recarga", cantidad, fecha)
        return True

    def registrar_movimiento(self, tipo, monto, fecha):
        Movimiento = Movimiento(tipo, monto, fecha, self)
        self.transacciones.append(movimiento)
        return movimiento


    def adquirir_plan(self, plan):
        self.plan = plan
        self.minutos = plan.minutos
        self.datos = plan.datos
        
    def llamar(self, minutos):
        costo = minutos * 100
        if self.saldo >= costo:
            self.saldo -= costo
            print(f"\nLlamada realizada. Duración: {minutos} minutos.\nSaldo restante: ${self.saldo}.")
        else:
            print("\nSaldo insuficiente para realizar la llamada...\n  Por favor recargue su cuenta... ")

    def navegar(self, gigas):
        costo = gigas * 1000
        if self.saldo >= costo:
            self.saldo -= costo
            print(f"\nNavegación realizada. Consumo: {gigas} Gb \nSaldo restante: ${self.saldo}. ")
        else:
            print("Saldo insuficiente para navegar... \n  Por favor recargue su cuenta... ")

    def enviar_mensaje_texto(self, cantidad):
        costo = cantidad * 200
        if self.saldo >= costo:
            self.saldo -= costo
            print(f"\n{cantidad} mensajes enviados.\n Saldo restante: ${self.saldo}. ")
        else:
            print("\nSaldo insuficiente para enviar mensajes...\n  Por favor recargue su cuenta... ")