class CalculadoraIVA:

    def __init__(self, precioBase):
        self.precioBase = precioBase

    def obtenerIVA(self):
        return self.precioBase * 0.21

    def precioTotal(self):
        return self.precioBase + self.obtenerIVA()


precio = float(input("Ingrese el precio del producto: "))

producto = CalculadoraIVA(precio)

print("RESULTADO DE LA CALCULADORA")
print("Precio base:", producto.precioBase)
print("IVA del 21%:", producto.obtenerIVA())
print("Precio total:", producto.precioTotal())