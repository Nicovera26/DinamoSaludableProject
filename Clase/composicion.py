class Motor:
    def encender(self):
        print("Encendiendo el motor")
        
    def apagar(self):
        print("Apagando el motor")
        
    
class Carro:
    def __init__(self):
        self.motor = Motor()
    
    def arrancar(self):
        print("Arrancando el carro")
        self.motor.encender()
        
    def detener(self):
        print("Deteniendo el carro")
        self.motor.apagar()

carro1 = Carro()
carro1.arrancar()
carro1.detener()