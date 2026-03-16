class movimiento:
    def __init__(self, tipo, monto, fecha, cliente):
        self.tipo = tipo
        self.monto = monto
        self.fecha = fecha
        self.cliente = cliente

    def validacion_movimiento(self):
        return f"[{self.fecha}] {self.tipo} - Cliente: {self.cliente.nombre} - Monto: ${self.monto}"