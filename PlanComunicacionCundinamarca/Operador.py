from Cliente import Cliente
from Plan import Plan

class Operador:
    def __init__(self, nombre):
        self.nombre = nombre
        self.cliente = {}
        self.planes = (Plan)

    def registrar_cliente(self, nombre, numero, identificacion, tipo_cliente="Prepago"):
        if numero in self.cliente:
            print("El número ya está registrado.")
            return None
        cliente = Cliente(nombre, numero, numero_identificacion=identificacion, tipo_de_cliente=tipo_cliente)
        self.cliente[numero] = cliente
        print(f"Cliente {nombre} registrado con éxito.")
        return cliente


    def encontrar_cliente(self, numero):
        return self.cliente.get(numero, None)

    def base_clientes(self):
        return self.cliente

    def manejar_planes(self):
        return self.planes