edad = int(input("Ingrese su edad: "))

if edad < 18:
    print("Eres menor de edad")
elif edad >= 18 and edad < 65:
    print("Eres adulto")
elif edad >= 65:
    print("Eres adulto mayor")