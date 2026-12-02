def calcular(precio, porcentaje):
    descuento = precio * porcentaje / 100
    final = precio - descuento
    print("Descuento:", descuento)
    print("Final:", final)

calcular(100, 20)
