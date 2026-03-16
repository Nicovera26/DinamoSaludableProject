
def area_cuadrado(lado):
    return lado * lado

def area_rectangulo(base, altura):
    return base * altura

def area_circulo(radio):
    from math import pi
    return pi * (radio ** 2)


def main():
    print("calculadora de areas con modularidad")