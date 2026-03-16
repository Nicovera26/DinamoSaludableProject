#Ejercicio 4

class Producto:
    def __init__(self, nombre, precio, stock, codigo):
        self.nombre = nombre
        self.precio = float(precio)
        self.stock = int(stock)
        self.codigo = codigo

    def vender(self, cantidad):
        if cantidad <= 0:
            print("La cantidad debe ser positiva")
        elif cantidad > self.stock:
            print("No hay suficiente stock")
        else:
            self.stock -= cantidad
            print(f"Se vendieron {cantidad} unidades. Stock actual: {self.stock}")

    def reabastecer(self, cantidad):
        if cantidad > 0:
            self.stock += cantidad
            print(f"Se agregaron {cantidad} unidades. Stock actual: {self.stock}")

    def aplicar_descuento(self, porcentaje):
        if 0 < porcentaje < 100:
            self.precio -= self.precio * (porcentaje / 100)
            print(f"Nuevo precio con {porcentaje}% de descuento: {self.precio:.2f}")

    def mostrar(self):
        print(f"\nProducto: {self.nombre}, Precio: {self.precio:.2f}, Stock: {self.stock}, Código: {self.codigo}")

nombre = input("Nombre del producto: ")
precio = float(input("Precio: "))
stock = int(input("Stock inicial: "))
codigo = input("Código: ")

producto = Producto(nombre, precio, stock, codigo)
producto.mostrar()
producto.vender(int(input("¿Cuántas unidades vender?: ")))
producto.reabastecer(int(input("¿Cuántas unidades reabastecer?: ")))
producto.aplicar_descuento(float(input("Porcentaje de descuento: ")))
producto.mostrar()