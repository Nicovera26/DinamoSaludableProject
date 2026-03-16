from postpago import Postpago

class Basico(Postpago):
    def __init__(self):
        super().__init__(nombre="Plan Básico", minutos=200, datos=5, precio=30000)