class persona:
    
    def __init__(self, **kwargs):
        print(kwargs)
        self.nombre = kwargs.get("nombre", "desconocido")
        self.edad = kwargs.get("edad", 0)
        self.ciudad = kwargs.get("ciudad", "No especificada")
        
    def mostrar_info(self):
        print(f"Nombre: {self.nombre}, Edad: {self.edad}, Ciudad: {self.ciudad}")
        
p1 = persona(nombre="Ana", edad=25)
p2 = persona(nombre="Juan", ciudad="Madrid")
p3 = persona(nombre="Maria", ciudad="Barcelona")
p4 = persona(nombre="Juan", edad=25, ciudad="Madrid")