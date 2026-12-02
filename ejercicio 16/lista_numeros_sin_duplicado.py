lista_numeros = []
lista_numeros_sin_duplicados = []


def ingresar_numeros():

    cantidad = int(input("¿Cuántos números desea ingresar a la lista?: "))

    for indice in range(cantidad):

        numero = input(f"Ingrese el número {indice + 1}: ")

        lista_numeros.append(numero)


def eliminar_duplicados(lista):

    for indice in range(len(lista)):

        numero_actual = lista[indice]

        if numero_actual not in lista_numeros_sin_duplicados:
            lista_numeros_sin_duplicados.append(numero_actual)


def mostrar_resultados():

    print("\n")
    print("Lista con duplicados:", lista_numeros)
    print("Lista sin duplicados:", lista_numeros_sin_duplicados)


def ejecutar():

    ingresar_numeros()

    eliminar_duplicados(lista_numeros)

    mostrar_resultados()


if __name__ == "__main__":

    ejecutar()