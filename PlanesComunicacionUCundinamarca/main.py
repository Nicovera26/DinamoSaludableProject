from prepago import Prepago
from basico import Basico
from estandar import Estandar
from premium import Premium
from cliente import Cliente

# Cliente con plan Prepago
prepago = Prepago(saldo=10000, minutos=100, datos=2)
c1 = Cliente("Juan Pérez", prepago)
c1.imprimir_informacion()

print("__"*20)

# Cliente con plan Básico
basico = Basico()
c2 = Cliente("Ana Gómez", basico)
c2.imprimir_informacion()

print("__"*20)

# Cliente con plan Estándar
estandar = Estandar()
c3 = Cliente("Luis Torres", estandar)
c3.imprimir_informacion()

print("__"*20)

# Cliente con plan Premium
premium = Premium()
c4 = Cliente("Carolina Ruiz", premium)
c4.imprimir_informacion()

