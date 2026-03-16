class Persona:
    def __init__(self, nombre, edad=0):
        self.nombre = nombre
        self.edad = edad
        
        
    def __str__ (self):
        return f"Nombre: {self.nombre}, Edad: {self.edad}"
    
p = Persona("Juan")
p2 = Persona("Juan", 20)


print(p)
print(p2)