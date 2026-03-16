class Mascota:
    def __init__(self, nombre, especie, raza, edad, dueño):
        self.nombre = self.validar_nombre(nombre)
        self.especie = especie
        self.raza = raza
        self.edad = self.validar_edad(edad)
        self.dueño = dueño
        self.historial_medico = []

    def validar_nombre(self, nombre):
        if not nombre.replace(" ", "").isalpha():
            raise ValueError("El nombre de la mascota debe contener solo letras y espacios")
        return nombre.title()

    def validar_edad(self, edad):
        if not isinstance(edad, int) or edad < 0:
            raise ValueError("La edad debe ser un número entero positivo")
        return edad

    def agregar_consulta(self, consulta):
        self.historial_medico.append(consulta)

    def mostrar_historial(self):
        if not self.historial_medico:
            print(f"No hay historial médico para {self.nombre}")
            return
        print(f"Historial médico de {self.nombre}:")
        for c in self.historial_medico:
            print(f"- Fecha: {c.fecha}, Motivo: {c.motivo}, Diagnóstico: {c.diagnostico}, Tratamiento: {c.tratamiento}")
