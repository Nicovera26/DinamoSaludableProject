class calculadora:
    def sumar(self, *valores):
        print(valores)
        return sum(valores)
    
calculadora = calculadora()
print(calculadora.sumar(5, 10))
print(calculadora.sumar(5, 10, 15))
print(calculadora.sumar(1,2,3,4))
    