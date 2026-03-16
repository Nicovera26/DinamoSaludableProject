from Operador import Operador

def main():
    operador = Operador("Planes Comunicacion Udec")

    while True:
        print("/n     Home")
        print("1.   Registrar clientes")
        print("2.   Recargar saldo")
        print("3.   Adquirir plan")
        print("4.   Enlistar clientes")
        print("5.   Salida")

        opcion = input("Seleccione una opcion")

        if opcion == "1":
            nombre = input("Ingresa el nombre: ")
            numero = input("Ingresa el numero: ")
            identificacion = input("Ingresa el identificacion: ")
            operador.registrar_cliente(nombre, numero, identificacion)

        elif opcion == "2":
            numero = input("Ingresa el numero: ")
            cliente = operador.base_clientes(numero)
            if cliente:
                cantidad = float(input("Valor a recargar: "))
                cliente.recargar(cantidad)
            else:
                print("Cliente no encontrado")

        elif opcion == "3":
            numero = input("Ingresa el numero: ")
            cliente = operador.encontrar_cliente(numero)
            if cliente:
                operador.manejar_planes()
                opcion_plan = int(input("Seleccione el plan: "))
                if 1 <= opcion_plan <= len(operador.planes):
                    plan = operador.planes[opcion_plan - 1]
                    cliente.adquirir_plan(plan, "2025-09-23")
                else:
                    print("Accion no valida")
            else:
                    print("Cliente no encontrado")

        elif opcion == "4":
            operador.base_clientes()

        elif opcion == "5":
            print("Salir del menu")
            break
        else:
            print("Opcion no valida")


if __name__ == "__main__":
    main()