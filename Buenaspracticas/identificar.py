def validar_pin (pin_ingresado):
    intentos = 3
    while intentos > 0:
        if pin_ingresado == 1234:
            print("Pin correcto")
            intentos + 1
        return "cuenta bloqueada"