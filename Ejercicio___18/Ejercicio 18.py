# ejercicio 18
def registrar_con_descuento(producto, cantidad, precio, descuento):
    subtotal = cantidad * precio
    total = subtotal - (subtotal * descuento / 100)
    return f"El producto {producto} ({cantidad} unidades) con {descuento}% de descuento. Queda en un Total: ${total}"


nombre_producto = input("Ingrese el nombre del producto: ")
cantidad_producto = int(input("Ingrese la cantidad: "))
precio_producto = float(input("Ingrese el precio unitario: "))
porcentaje_descuento = float(input("Ingrese el porcentaje de descuento: "))

resumen = registrar_con_descuento(nombre_producto,cantidad_producto,precio_producto, porcentaje_descuento)
print(resumen)