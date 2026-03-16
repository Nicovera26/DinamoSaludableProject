class Coche:
    def __init__(self, marca, modelo, precio):
        self.marca = marca
        self.modelo = modelo
        self.__precio = precio  # Atributo privado
        
    
    def obtener_precio(self):
        return self.__precio
    
    def establecer_precio(self, nuevo_precio):
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
        else:
            print
    
    def obtener_marca(self):
        return self.marca
    
    def establecer_marca(self, nueva_marca):
        self.marca = nueva_marca
        
mi_coche = Coche("Ferrari", "488 GTB", 10000)
mi_coche.marca = "toyota" #no es aceptable
mi_coche.establecer_marca("Toyota")
print(mi_coche.obtener_marca())
print(mi_coche.obtener_precio())
        