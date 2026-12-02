def calcular_promedio(num1, num2, num3):
    promedio = (num1 + num2 + num3) / 3
    return promedio 

num1 =float(input("\nescribe el numero 1: "))
num2 =float(input("\nescribe el numero 2: "))
num3 =float(input("\nescribe el numero 3: "))

resultado = calcular_promedio(num1, num2, num3)
print("\nel promedio es", resultado)