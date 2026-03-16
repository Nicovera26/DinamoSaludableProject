class Estudiante:
    
    nombre = ""
    edad = 0
    carrera = ""
    promedio = 0.0

    def __init__(self, nombre, edad, carrera, promedio):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera
        self.promedio = promedio

    def imprimir(self):
        print("------------------------------------")
        print("nombre: ", self.nombre)
        print("edad: ", self.edad)
        print("carrera: ", self.carrera)
        print("promedio: ", self.promedio)
        print("------------------------------------")

# Persona número 1
nombre = input("Ingrese el nombre de la persona 1:")
edad = input("Ingrese la edad de la persona 1:")
carrera = input("Ingrese la carrera de la persona 1:")
promedio = input("Ingrese el promedio de la persona 1:")
persona1 = Estudiante(nombre, edad, carrera, promedio)
persona1.imprimir()

# Persona número 2
nombre = input("Ingrese el nombre de la persona 2:")
edad = input("Ingrese la edad de la persona 2:")
carrera = input("Ingrese la carrera de la persona 2:")
promedio = input("Ingrese el promedio de la persona 2:")
persona2 = Estudiante(nombre, edad, carrera, promedio)
persona2.imprimir()