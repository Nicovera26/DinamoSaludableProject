nota = float(input("Ingrese la nota: "))

if nota >= 0 and nota <= 59:
    print("F, reprobó")
elif nota >= 60 and nota <= 69:
    print("D, reprobó")
elif nota >= 70 and nota <= 79:
    print("C, aprobó")
elif nota >= 80 and nota <= 89:
    print("B")
elif nota >= 90 and nota <= 100:
    print("A, aprobó")