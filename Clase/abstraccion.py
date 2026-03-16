from abc import ABC, abstractmethod

# Clase abstracta
class Vehiculo(ABC):

    @abstractmethod
    def arrancar(self):
        pass

    @abstractmethod
    def detener(self):
        pass


# Clases concretas que heredan de Vehiculo
class Carro(Vehiculo):
    def arrancar(self):
        return "El carro ha arrancado"

    def detener(self):
        return "El carro se ha detenido"


class Moto(Vehiculo):
    def arrancar(self):
        return "La moto ha arrancado"

    def detener(self):
        return "La moto se ha detenido"


# Uso
mi_carro = Carro()
print(mi_carro.arrancar())
print(mi_carro.detener())

mi_moto = Moto()
print(mi_moto.arrancar())
print(mi_moto.detener())