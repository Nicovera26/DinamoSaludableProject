# edad = int(input("Ingrese su edad: "))

# if edad <= 5:
#     print("primera infancia")
# elif not(edad >= 6 and edad <= 11):
#     print("infancia")
# elif edad >= 12 and edad <= 17:
#     print("adolescencia")
# elif edad >= 18 and edad <= 26:
#     print("juventud")
# elif edad >= 27 and edad <= 60:
#     print("adulto")
# else:
#     print("persona mayor")

dia = int(input("Ingrese el dia del mes: "))

if dia == 1:
    print("lunes")
elif dia == 2:
    print("martes")
elif dia == 3:
    print("miércoles")
    
match dia:
    case 1:
        print("lunes")
    case 2:
        print("martes")
    case 3:
        print("miércoles")