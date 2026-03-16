class Factura:
    def __init__(self, monto_base, consumos_extra, estado, fecha_emision, fecha_pago):
        self.monto_base = monto_base
        self.consumos_extra = 0
        self.estado = "Pendiente"
        self.fecha_emision = fecha_emision
        self.fecha_pago = None

    def consumo_extra(self, monto):
        self.consumos_extra += monto


    def total(self):
        self.total = self.monto_base + self.consumos_extra
        return self.total


    def pagar_factura(self):
        self.estado = "Pagado"
        self.fecha_pago = self.fecha_pago