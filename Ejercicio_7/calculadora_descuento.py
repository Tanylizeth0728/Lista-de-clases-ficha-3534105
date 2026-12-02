class CalculadoraDescuento:
    """
    Summary:
        Calculadora para determinar descuentos sobre precios.

    Description:
        Permite calcular el valor del descuento y el precio final
        de un producto a partir de su precio original y un porcentaje.
    """

    def __init__(self, precio: float, porcentaje: float):
        self.precio = precio
        self.porcentaje = porcentaje

    def calcular_descuento(self) -> float:
        """
        Summary:
            Calcula el valor del descuento.

        Returns:
            float: Valor monetario del descuento.
        """
        return self.precio * self.porcentaje / 100

    def calcular_precio_final(self) -> float:
        """
        Summary:
            Calcula el precio final después del descuento.

        Returns:
            float: Precio final del producto.
        """
        return self.precio - self.calcular_descuento()

    def mostrar_resultados(self):
        """
        Summary:
            Presenta los resultados de los cálculos.
        """
        descuento = self.calcular_descuento()
        precio_final = self.calcular_precio_final()

        print(f"Precio original: ${self.precio:.2f}")
        print(f"Porcentaje de descuento: {self.porcentaje}%")
        print(f"Descuento: ${descuento:.2f}")
        print(f"Precio final: ${precio_final:.2f}")


calculadora = CalculadoraDescuento(100, 20)
calculadora.mostrar_resultados()