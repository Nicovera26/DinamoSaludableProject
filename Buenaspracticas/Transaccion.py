tipos_transaccion = []
montos_transaccion = []
movimientos_sospechosos = []


def depositar(monto):
    if monto <= 0:
        print("  [!] El monto debe ser un número positivo.")
        if monto >= 500:
            movimientos_sospechosos.append(monto)
            print("Deposito sospechoso detectado")
        return        
    tipos_transaccion.append("Depósito")
    montos_transaccion.append(monto)
    print(f"  [✓] Depósito de ${monto:,.2f} registrado exitosamente.")
  

def calcular_saldo():
    saldo = 0.0
    for i in range(len(tipos_transaccion)):
        if tipos_transaccion[i] == "Depósito":
            saldo += montos_transaccion[i]
        elif tipos_transaccion[i] == "Retiro":
            saldo -= montos_transaccion[i]
    return saldo


def retirar(monto):
    if monto <= 0:
        print("  [!] El monto debe ser un número positivo.")
        return
    saldo_actual = calcular_saldo()
    if monto > saldo_actual:
        print(f"  [!] Fondos insuficientes. Saldo disponible: ${saldo_actual:,.2f}")
    else:
        tipos_transaccion.append("Retiro")
        montos_transaccion.append(monto)
        print(f"  [✓] Retiro de ${monto:,.2f} registrado exitosamente.")


def imprimir_estado():
    print("\n" + "=" * 45)
    print("       CODEBANK — ESTADO DE CUENTA")
    print("=" * 45)

    if len(tipos_transaccion) == 0:
        print("  Aún no hay transacciones registradas.")
    else:
        print(f"  {'#':<5} {'Tipo':<15} {'Monto':>12}")
        print("  " + "-" * 35)
        for i in range(len(tipos_transaccion)):
            signo = "+" if tipos_transaccion[i] == "Depósito" else "-"
            print(f"  {i + 1:<5} {tipos_transaccion[i]:<15} {signo}${montos_transaccion[i]:>10,.2f}")

    print("  " + "-" * 35)
    print(f"  {'SALDO DISPONIBLE':.<30} ${calcular_saldo():>8,.2f}")
    print("=" * 45 + "\n")
    
    
def consulta_movimiento_peligroso():
    for i in range (len(movimientos_sospechosos)):
        print(i)
    

def main():
    print("\n  Bienvenido al cajero automático CodeBank")

    while True:
        print("\n-------- MENÚ PRINCIPAL --------")
        print("  1. Depositar")
        print("  2. Retirar")
        print("  3. Estado de cuenta")
        print("  4. Salir")
        print("5 consulta movimiento peligroso")
        print("--------------------------------")

        opcion = input("  Seleccione una opción (1-5): ").strip()

        if opcion == "1":
            try:
                monto = float(input("  Ingrese el monto a depositar: $"))
                depositar(monto)
            except ValueError:
                print("  [!] Por favor ingrese un número válido.")

        elif opcion == "2":
            try:
                monto = float(input("  Ingrese el monto a retirar: $"))
                retirar(monto)
            except ValueError:
                print("  [!] Por favor ingrese un número válido.")

        elif opcion == "3":
            imprimir_estado()
            
        elif opcion == "4":
            consulta_movimiento_peligroso()

        elif opcion == "5":
            print("\n  Gracias por usar CodeBank.\n")
            break
        else:
            print("  [!] Opción inválida. Por favor elija entre 1 y 5.")



if __name__ == "__main__":
    main()