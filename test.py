# ============================================================
# SISTEMA DE EJECUCION DE EJERCICIOS
# FICHA SENA: 3534105
# ============================================================


# ============================================================
# FUNCIONES DE LOS EJERCICIOS
# ============================================================

def ejercicio_1():

    class CalculadoraBasica:

        def __init__(self, numero1, numero2):
            self.num1 = numero1
            self.num2 = numero2

        def sumar(self):
            resultado = self.num1 + self.num2
            return resultado

        def restar(self):
            resultado = self.num1 - self.num2
            return resultado

    numero1 = float(input("Ingresa el primer número: "))
    numero2 = float(input("Ingresa el segundo número: "))

    calculadora = CalculadoraBasica(numero1, numero2)

    print("La suma es:", calculadora.sumar())
    print("La resta es:", calculadora.restar())

    # Aqui va el codigo del ejercicio 1


def ejercicio_2():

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

    # Aqui va el codigo del ejercicio 2


def ejercicio_3():

    print("\nEjecutando ejercicio 3...\n")

    # Aqui va el codigo del ejercicio 3


def ejercicio_4():

    print("\nEjecutando ejercicio 4...\n")

    # Aqui va el codigo del ejercicio 4


def ejercicio_5():

    print("\nEjecutando ejercicio 5...\n")

    # Aqui va el codigo del ejercicio 5


def ejercicio_6():

    print("\nEjecutando ejercicio 6...\n")

    # Aqui va el codigo del ejercicio 6


def ejercicio_7():

    print("\nEjecutando ejercicio 7...\n")

    # Aqui va el codigo del ejercicio 7


def ejercicio_8():

    print("\nEjecutando ejercicio 8...\n")

    # Aqui va el codigo del ejercicio 8


def ejercicio_9():

    print("\nEjecutando ejercicio 9...\n")

    # Aqui va el codigo del ejercicio 9


def ejercicio_10():

    print("\nEjecutando ejercicio 10...\n")

    # Aqui va el codigo del ejercicio 10


def ejercicio_11():

    print("\nEjecutando ejercicio 11...\n")

    # Aqui va el codigo del ejercicio 11


def ejercicio_12():

    print("\nEjecutando ejercicio 12...\n")

    # Aqui va el codigo del ejercicio 12


def ejercicio_13():

    print("\nEjecutando ejercicio 13...\n")

    # Aqui va el codigo del ejercicio 13


def ejercicio_14():

    print("\nEjecutando ejercicio 14...\n")

    # Aqui va el codigo del ejercicio 14


def ejercicio_15():

    print("\nEjecutando ejercicio 15...\n")

    # Aqui va el codigo del ejercicio 15


def ejercicio_16():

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



def ejercicio_17():

    print("\nEjecutando ejercicio 17...\n")

    # Aqui va el codigo del ejercicio 17


# ============================================================
# FUNCION: MOSTRAR MENU
# ============================================================

def mostrar_menu():

    print("\n" + "=" * 55)
    print("          EJECUTOR DE EJERCICIOS PYTHON")
    print("                 FICHA 3534105")
    print("=" * 55)

    for numero in range(1, 18):

        print(f"{numero:02d}. Ejecutar ejercicio {numero}")

    print("-" * 55)
    print("00. Salir")
    print("=" * 55)


# ============================================================
# FUNCION: SOLICITAR OPCION
# ============================================================

def seleccionar_ejercicio():

    while True:

        try:

            opcion = int(input("\nSeleccione el ejercicio que desea ejecutar: "))

            if opcion == 0:

                return opcion

            elif 1 <= opcion <= 17:

                return opcion

            else:

                print("\nError: Seleccione un ejercicio entre 1 y 17.")

        except ValueError:

            print("\nError: Debe ingresar un numero entero.")


# ============================================================
# FUNCION: EJECUTAR EJERCICIO SELECCIONADO
# ============================================================

def ejecutar_ejercicio(opcion):

    if opcion == 1:
        ejercicio_1()

    elif opcion == 2:
        ejercicio_2()

    elif opcion == 3:
        ejercicio_3()

    elif opcion == 4:
        ejercicio_4()

    elif opcion == 5:
        ejercicio_5()

    elif opcion == 6:
        ejercicio_6()

    elif opcion == 7:
        ejercicio_7()

    elif opcion == 8:
        ejercicio_8()

    elif opcion == 9:
        ejercicio_9()

    elif opcion == 10:
        ejercicio_10()

    elif opcion == 11:
        ejercicio_11()

    elif opcion == 12:
        ejercicio_12()

    elif opcion == 13:
        ejercicio_13()

    elif opcion == 14:
        ejercicio_14()

    elif opcion == 15:
        ejercicio_15()

    elif opcion == 16:
        ejercicio_16()

    elif opcion == 17:
        ejercicio_17()


# ============================================================
# FUNCION PRINCIPAL
# ============================================================

def main():

    while True:

        mostrar_menu()

        opcion = seleccionar_ejercicio()

        if opcion == 0:

            print("\nFinalizando el programa...")

            break

        ejecutar_ejercicio(opcion)

        input("\nPresione ENTER para regresar al menu...")


# ============================================================
# PUNTO DE ENTRADA
# ============================================================

if __name__ == "__main__":

    main()