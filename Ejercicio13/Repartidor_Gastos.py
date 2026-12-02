totalFactura = 120000
numeroPersonas = 4

def divisionEquitativa(totalFactura, numeroPersonas):
    resultado = totalFactura / numeroPersonas
    return resultado

resultado = divisionEquitativa(totalFactura, numeroPersonas)

print("total de la factura: ", totalFactura)
print("numero de personas: ", numeroPersonas)
print("cada persona debe pagar: ", resultado)