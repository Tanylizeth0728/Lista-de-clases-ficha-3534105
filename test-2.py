"""
TEST DE EJECUCIÓN DE EJERCICIOS MEDIANTE FROM E IMPORT
FICHA 3534105 - ADSO

Summary:
    Programa de prueba diseñado para centralizar la ejecución de los
    ejercicios de programación mediante importaciones explícitas
    utilizando las instrucciones from e import de Python.

Description:
    Implementa un menú interactivo que permite seleccionar y ejecutar
    los ejercicios organizados en diferentes paquetes o carpetas.

    A diferencia de una solución basada en el recorrido dinámico de
    directorios, este programa utiliza importaciones directas para
    acceder a las clases, funciones y módulos de cada ejercicio.

Estructura del programa:

    - menu_principal():
        Presenta el menú de opciones y controla el flujo general
        mediante un ciclo while.

    - elegir_ejercicio():
        Solicita la opción al usuario y valida que se encuentre
        dentro del rango establecido.

    - ejecutar_ejercicios(opcion):
        Evalúa la opción seleccionada y realiza la importación
        correspondiente mediante from e import.

Funcionamiento:
    1. Presenta los 18 ejercicios disponibles.
    2. Solicita al usuario seleccionar un ejercicio.
    3. Valida la opción ingresada.
    4. Importa explícitamente los elementos del módulo seleccionado.
    5. Permite regresar al menú principal para ejecutar otro ejercicio.
    6. Finaliza el programa cuando el usuario selecciona la opción 0.

Objetivo:
    Aplicar y comprender el mecanismo de importación de módulos,
    clases y funciones en Python mediante from e import, fortaleciendo
    el manejo de paquetes, la modularidad y la organización del código.

Nota:
    Las importaciones de Python se almacenan en caché mediante
    sys.modules. Por esta razón, importar nuevamente un módulo no
    garantiza que se ejecute otra vez su código de nivel superior.
"""


import sys


def menu_principal():

    while True:

        print("\n#####################################################\n")
        print("      Menú de ejercicios ficha 3534105 ADSO-2026\n")
        print("-" * 52, "\n")

        ejercicios = [f"Ejercicio {i}" for i in range(1, 19)]

        for i in range(6):

            columna1 = ejercicios[i]
            columna2 = ejercicios[i + 6]
            columna3 = ejercicios[i + 12]

            print(f"{columna1:<20}{columna2:<20}{columna3:<20}")

        print("\n\n0. Salir\n")
        print("-" * 52)
        print("\n#####################################################\n")

        opcion = elegir_ejercicio()

        if opcion == 0:
            print("\nSaliendo del programa...")
            sys.exit()

        ejecutar_ejercicios(opcion)


def elegir_ejercicio():

    opcion = int(input("Ingrese un número entre (0-18): "))

    while opcion < 0 or opcion > 18:

        print("\nOpción no válida. Intente nuevamente.\n")
        opcion = int(input("Ingrese un número entre (0-18): "))

    return opcion


def ejecutar_ejercicios(opcion: int):

    print("\n")

    if opcion == 1:
        from Ejercicio_1.Ejercicio1 import CalculadoraBasica

    elif opcion == 2:
        from Ejercicio_2.CalculadoraAreaCuadrado import calcular_area, calcular_perimetro

    elif opcion == 3:
        from Ejercicio_3.clase_conversor_temperatura import ConversorTemperatura

    elif opcion == 4:
        from Ejercicio_4.estadistica_simple import calcular_promedio

    elif opcion == 5:
        from Ejercicio_5.linea_de_iva import CalculadoraIVA

    elif opcion == 6:
        from Ejercicio_6.ejercicio6 import OperacionesPotencia

    elif opcion == 7:
        from Ejercicio_7.calculadora_descuento import CalculadoraDescuento

        calculadora = CalculadoraDescuento(100, 20)
        calculadora.mostrar_resultados()

    elif opcion == 8:
        from Ejercicio_8.gerometrica_circulo import area, circunferencia

    elif opcion == 9:
        from Ejercicio_9.conver_medidad import ConvertidorMedidas

    elif opcion == 10:
        from Ejercicio___10.calculadora_triangulo import calcular_area

    elif opcion == 11:
        from Ejercicio___11.ejercicio import AhorroPersonal

    elif opcion == 12:
        from Ejercicio___12.calculadora_IMC import calculadora_IMC

    elif opcion == 13:
        from Ejercicio___13.Repartidor_Gastos import divisionEquitativa

    elif opcion == 14:
        from Ejercicio___14.CalculadoraVelocidad import calcularVelocidadMedia

    elif opcion == 15:
        from Ejercicio___15.AnalisisNumerico import es_par

    elif opcion == 16:
        from Ejercicio___16.lista_numeros_sin_duplicado import ejecutar,eliminar_duplicados,mostrar_resultados

    elif opcion == 17:
        from Ejercicio___17.Ejercicio17 import listas

    elif opcion == 18:
        from Ejercicio___18.Ejercicio_18 import registrar_con_descuento


menu_principal()