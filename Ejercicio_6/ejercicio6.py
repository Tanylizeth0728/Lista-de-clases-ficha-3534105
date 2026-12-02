class OperacionesPotencia:

    def __init__(self, base, exponente):
        
        if type(base) == int:
            self.base = int(base)
        else:
            self.base = float(base)

        if type(exponente) == int:
            self.exponente = int(exponente)
        else:
            self.exponente = float(exponente)

    
    def calcularPotencia(self):
       
        if self.exponente == 0:
            return 1
        else:
            return self.base ** self.exponente

    def calcularCuadrado(self):
        return self.base ** 2

dato_base = float(input("Ingresa la base: "))
dato_exponente = float(input("Ingresa el exponente: "))

operacion = OperacionesPotencia(dato_base, dato_exponente)

resultado_potencia = operacion.calcularPotencia()
resultado_cuadrado = operacion.calcularCuadrado()

print("La base es:", operacion.base)
print("El exponente es:", operacion.exponente)

print("Resultado de la potencia:", resultado_potencia)
print("Resultado del cuadrado:", resultado_cuadrado)

if resultado_cuadrado > 100:
    print("El cuadrado es un número grande (mayor a 100).")
else:
    print("El cuadrado es un número pequeño (menor o igual a 100).")