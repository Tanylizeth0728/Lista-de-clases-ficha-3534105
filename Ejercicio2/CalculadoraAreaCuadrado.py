def calcular_area(lado: float):
    area = lado**2
    return area
def calcular_perimetro(lado: float):
    perimetro = lado*4
    return perimetro

lado = float(input("ingrese el tamaño de los lados del cuadrado"))
area = calcular_area(lado)
perimetro = calcular_perimetro(lado)
print(f"el area es {area}")
print(f"el preimetro es{perimetro}")