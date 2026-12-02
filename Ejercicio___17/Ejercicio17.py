
def listas():
# 1. solicitar os numeros al usuario y convertirlos en una lista de 

    lista_original = [28,93,5,36,8,6]


    #2. Crear una segunda lista conservando la primera

    lista_sin_duplicar = []

    for numero in lista_original:
        if numero != lista_sin_duplicar:
            lista_sin_duplicar.append(numero)

    print('lista original' , lista_original)
    print('lista sin duplicar:' , lista_sin_duplicar)
