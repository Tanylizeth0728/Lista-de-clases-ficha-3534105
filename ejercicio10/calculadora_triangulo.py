def calcular_area(base, altura):
    area = (base * altura)
    return area
base = float(input('ingrese la base del triangulo: '))
altura = float(input('ingrese la altura del triangulo: '))
resultado = calcular_area(base, altura)

print('base:', base)
print('altura:',altura)
print('area:',resultado)
