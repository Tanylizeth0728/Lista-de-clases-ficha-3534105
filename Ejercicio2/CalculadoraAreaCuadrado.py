def calcular_area(lado: float):
    area = lado**2
    return area
def calcular_perimetro(lado: float):
    perimetro = lado*4
    return perimetro

lado = 5
area = calcular_area(lado)
perimetro = calcular_perimetro(lado)
print(area)
print(perimetro)