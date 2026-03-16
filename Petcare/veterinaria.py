class Usuario:
    def __init__(self, nombre, identificacion, tipo):
        self.nombre = nombre
        self.identificacion = identificacion
        self.tipo = tipo


class Dueño(Usuario):
    def __init__(self, identificacion):
        nombre = self.ingresar_nombre('dueño')
        super().__init__(nombre, identificacion, 'dueño')
        self.correo = self.ingresar_correo()
        self.telefono = self.ingresar_telefono()
        self.mascotas = []

    def ingresar_nombre(self, persona):
        while True:
            nombre_persona = input(f'Introduce el nombre del {persona}: ')
            if nombre_persona.replace(" ", "").isalpha():
                return nombre_persona.title()
            else:
                print('El nombre no puede contener números ni caracteres especiales')

    def ingresar_correo(self):
        while True:
            correo_persona = input("Introduce correo del dueño: ").lower()
            if ("@" in correo_persona) and ("." in correo_persona[correo_persona.index("@")+1:]) and (correo_persona.count("@") == 1):
                return correo_persona
            else:
                print("El correo electrónico no es válido")

    def ingresar_telefono(self):
        while True:
            telefonoPersona = input('Digite número celular: ')
            if not telefonoPersona.isdigit():
                print("Debes ingresar solo valores numéricos")
                continue
            elif len(telefonoPersona) == 10 and telefonoPersona[0] == "3":
                return int(telefonoPersona)
            else:
                print("Debes ingresar un número celular válido")

    def registrar_mascota(self, mascota):
        self.mascotas.append(mascota)

    @property
    def es_vip(self):
        return len(self.mascotas) >= 3


class Veterinario(Usuario):
    def __init__(self, identificacion):
        super().__init__(identificacion, 'veterinario')

    def registrar_diagnostico(self, consulta, diagnostico, tratamiento):
        consulta.diagnostico = diagnostico
        consulta.tratamiento = tratamiento


class Mascota:
    def __init__(self, especie, raza, edad, dueño):
        self.nombre = self.ingresar_nombre('mascota')
        self.especie = especie
        self.raza = raza
        self.edad = edad
        self.dueno = dueño
        self.historial = []

    def ingresar_nombre(self, tipo_mascota):
        while True:
            nombre_mascota = input(f'Ingrese el nombre de la {tipo_mascota}: ')
            if nombre_mascota.replace(" ", "").isalpha():
                return nombre_mascota.title()
            else:
                print('El nombre de la mascota no puede contener números, espacios al inicio/final ni caracteres especiales')

    def agregar_consulta(self, consulta):
        self.historial.append(consulta)

    def mostrar_historial(self):
        if not self.historial:
            print("No hay historial médico.")
        else:
            for consulta in self.historial:
                print(consulta)


class Consulta:
    def __init__(self, fecha, motivo, mascota):
        self.fecha = fecha
        self.motivo = motivo
        self.mascota = mascota
        self.diagnostico = None
        self.tratamiento = None

    def __str__(self):
        return f"""
Fecha: {self.fecha}
Motivo: {self.motivo}
Diagnóstico: {self.diagnostico if self.diagnostico else 'Pendiente'}
Tratamiento: {self.tratamiento if self.tratamiento else 'Pendiente'}
"""


def main():
    print("Sistema Veterinaria PetCare")

    identificacion_dueño = input("Ingrese la identificación del dueño: ")
    dueño = Dueño(identificacion_dueño)

    while True:
        try:
            identificacion_veteterinario = input("Ingrese la identificación del veterinario: ")
            if identificacion_veteterinario.isdigit():
                veterinario = Veterinario(identificacion_veteterinario)
                break
        except:
            print("La identificación debe contener solo números. Intente de nuevo.")
        
    
    while True:
        print("\n Registro de Mascota ")
        especie = input("Especie: ")
        raza = input("Raza: ")
        edad = int(input("Edad (años): "))
        try:
            if edad > 0:
                pass  
            else:
                print("Debe ingresar un número entero positivo para la edad")
                return
        except:
            print("Debe ingresar un número entero para la edad")
            return

        mascota = Mascota(especie, raza, edad, dueño)
        dueño.registrar_mascota(mascota)

        print("\n Agendar Consulta ")
        fecha = input("Fecha (dd/mm/aaaa): ")
        motivo = input("Motivo de la consulta: ")
        consulta = Consulta(fecha, motivo, mascota)
        mascota.agregar_consulta(consulta)

        print("\n Registrar Diagnóstico ")
        diagnostico = input("Diagnóstico: ")
        tratamiento = input("Tratamiento: ")
        veterinario.registrar_diagnostico(consulta, diagnostico, tratamiento)

        print(f"\nHistorial de {mascota.nombre}:")
        mascota.mostrar_historial()

        otra_mascota = input("\n¿Desea registrar otra mascota? (s/n): ")
        if otra_mascota.lower() != 's':
            break

    if dueño.es_vip:
        print(f"\n{dueño.nombre} es cliente VIP (preferencial).")
    else:
        print(f"\n{dueño.nombre} no es cliente VIP.")


if __name__ == "__main__":
    main()
