from usuario import Dueño, Veterinario
from mascota import Mascota
from consulta import Consulta

def input_correo():
    while True:
        correoPersona = input("Introduce correo de la persona: ").lower()
        if ("@" in correoPersona) and ("." in correoPersona[correoPersona.index("@")+1:]) and (correoPersona.count("@") == 1):
            return correoPersona
        else:
            print("El correo electrónico no es válido")

def input_telefono():
    while True:
        telefonoPersona = input('Digite número celular: ')
        if not telefonoPersona.isdigit():
            print("Debes ingresar solo valores numéricos")
            continue
        elif len(telefonoPersona) == 10 and telefonoPersona[0] == "3":
            return telefonoPersona
        else:
            print("Debes ingresar un número celular válido")

def main():
    print("Registro de Dueño")
    nombre_dueño = input("Nombre completo: ")
    identificacion_dueño = input("Identificación: ")
    correo_dueño = input_correo()
    telefono_dueño = input_telefono()

    try:
        duenio = Dueño(nombre_dueño, identificacion_dueño, correo_dueño, telefono_dueño)
    except ValueError as e:
        print(f"Error en datos del dueño: {e}")
        return

    print("\nRegistro de Mascota")
    nombre_mascota = input("Nombre de la mascota: ")
    especie = input("Especie: ")
    raza = input("Raza: ")
    while True:
        try:
            edad = int(input("Edad (años): "))
            if edad < 0:
                print("La edad debe ser un número positivo")
                continue
            break
        except ValueError:
            print("Debe ingresar un número entero para la edad")

    try:
        mascota = Mascota(nombre_mascota, especie, raza, edad, duenio)
        duenio.registrar_mascota(mascota)
    except ValueError as e:
        print(f"Error en datos de la mascota: {e}")
        return

    print("\nAgendar Consulta")
    fecha = input("Fecha (dd/mm/aaaa): ")
    motivo = input("Motivo de la consulta: ")
    consulta = Consulta(fecha, motivo)
    mascota.agregar_consulta(consulta)

    print("\nRegistro de Veterinario")
    nombre_vet = input("Nombre completo: ")
    identificacion_vet = input("Identificación: ")
    correo_vet = input_correo()
    telefono_vet = input_telefono()

    try:
        veterinario = Veterinario(nombre_vet, identificacion_vet, correo_vet, telefono_vet)
    except ValueError as e:
        print(f"Error en datos del veterinario: {e}")
        return

    print("\nRegistrar diagnóstico y tratamiento")
    diagnostico = input("Diagnóstico: ")
    tratamiento = input("Tratamiento prescrito: ")
    veterinario.registrar_diagnostico(consulta, diagnostico, tratamiento)

    print("\n--- Historial Médico ---")
    mascota.mostrar_historial()

if __name__ == "__main__":
    main()
