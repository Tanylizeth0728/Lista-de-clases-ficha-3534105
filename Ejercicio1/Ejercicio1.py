class CalculadoraBasica:

    def __init__(self, numero1, numero2):
        self.num1 = numero1
        self.num2 = numero2

    def sumar(self):
        resultado = self.num1 + self.num2
        return resultado

    def restar(self):
        resultado = self.num1 - self.num2
        return resultado

numero1 = float(input("Ingresa el primer número: "))
numero2 = float(input("Ingresa el segundo número: "))

calculadora = CalculadoraBasica(numero1, numero2)

print("La suma es:", calculadora.sumar())
print("La resta es:", calculadora.restar())