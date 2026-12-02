# ============================================================
# PROYECTO: MINI IA QUE DECIDE TU FUTURO
# Evaluacion practica de Python
# ============================================================


# ============================================================
# PARTE III - DESARROLLO DEL SISTEMA
# ============================================================

# ACTIVIDAD 1: Calcular promedio


def calcular_nivel(python, matematicas):

    promedio = (python + matematicas) / 2

    return promedio


# ACTIVIDAD 2: Evaluar nivel de acceso


def evaluar(nivel, experiencia):

    if nivel >= 85 and experiencia == True:

        return "Acceso Total"

    elif nivel >= 70:

        return "Acceso Limitado"

    else:

        return "Acceso Denegado"


# ACTIVIDAD 3: Sistema principal de IA


def sistema_ia(nombre, python, matematicas, experiencia=False):

    nivel = calcular_nivel(python, matematicas)

    acceso = evaluar(nivel, experiencia)

    mensaje = (
        f"\n{'=' * 50}\n"
        f"         RESULTADO DE EVALUACION\n"
        f"{'=' * 50}\n"
        f"Nombre: {nombre}\n"
        f"Nivel de Python: {python}\n"
        f"Nivel de Matematicas: {matematicas}\n"
        f"Experiencia en IA: {experiencia}\n"
        f"Promedio: {nivel:.2f}\n"
        f"Resultado: {acceso}\n"
        f"{'=' * 50}"
    )

    return mensaje


# ============================================================
# PARTE IV - ARGUMENTOS POR NOMBRE
# ============================================================

def pruebas_argumentos():

    print("\n========== ARGUMENTOS POSICIONALES ==========")

    resultado1 = sistema_ia("Carlos", 95, 90, True)

    print(resultado1)


    print("\n========== KEYWORD ARGUMENTS ==========")

    resultado2 = sistema_ia(
        matematicas=90,
        experiencia=True,
        nombre="Ana",
        python=95
    )

    print(resultado2)


    print("\n========== VALORES POR DEFECTO ==========")

    resultado3 = sistema_ia(
        "Pedro",
        80,
        75
    )

    print(resultado3)


    print("\n========== COMBINACION DE ARGUMENTOS ==========")

    resultado4 = sistema_ia(
        "Laura",
        matematicas=95,
        python=100,
        experiencia=True
    )

    print(resultado4)


# ============================================================
# PARTE V - RETOS DE PROGRAMACION
# ============================================================


# RETO 1: Funcion de clasificacion por edad


def clasificar_edad(edad):

    if edad < 18:

        return "Menor de edad"

    elif edad < 60:

        return "Adulto"

    else:

        return "Adulto mayor"


# RETO 2: Funcion con multiples valores por defecto


def registrar_usuario(
    nombre,
    apellido,
    pais="Colombia",
    estado="Activo"
):

    descripcion = (
        f"\nNombre: {nombre}"
        f"\nApellido: {apellido}"
        f"\nPais: {pais}"
        f"\nEstado: {estado}"
    )

    return descripcion


# RETO 3: Composicion de funciones


def calcular_cuadrado(numero):

    return numero ** 2


def sumar_diez(numero):

    return numero + 10


def calcular_resultado(numero):

    resultado = sumar_diez(calcular_cuadrado(numero))

    return resultado


# RETO 4: Validacion de resultados


def validar_nivel(valor):

    if valor < 0 or valor > 100:

        return False

    return True


def sistema_ia_validado(nombre, python, matematicas, experiencia=False):

    if not validar_nivel(python):

        return "Error: El nivel de Python debe estar entre 0 y 100."

    if not validar_nivel(matematicas):

        return "Error: El nivel de Matematicas debe estar entre 0 y 100."

    return sistema_ia(
        nombre=nombre,
        python=python,
        matematicas=matematicas,
        experiencia=experiencia
    )


# ============================================================
# PRUEBAS INDIVIDUALES
# ============================================================


def pruebas_calcular_nivel():

    print("\n========== PRUEBAS DE CALCULAR_NIVEL ==========")

    print(calcular_nivel(100, 100))
    print(calcular_nivel(80, 60))
    print(calcular_nivel(50, 90))
    print(calcular_nivel(30, 40))


def pruebas_evaluar():

    print("\n========== PRUEBAS DE EVALUAR ==========")

    print(evaluar(95, True))
    print(evaluar(90, False))
    print(evaluar(85, True))
    print(evaluar(70, False))
    print(evaluar(69, True))
    print(evaluar(40, False))


def pruebas_retos():

    print("\n========== RETO 1: CLASIFICACION POR EDAD ==========")

    print(clasificar_edad(15))
    print(clasificar_edad(35))
    print(clasificar_edad(65))


    print("\n========== RETO 2: REGISTRO DE USUARIOS ==========")

    print(registrar_usuario("Carlos", "Perez"))

    print(registrar_usuario(
        nombre="Ana",
        apellido="Lopez",
        pais="Colombia",
        estado="Inactivo"
    ))


    print("\n========== RETO 3: COMPOSICION DE FUNCIONES ==========")

    print(calcular_cuadrado(5))
    print(sumar_diez(25))
    print(calcular_resultado(5))


    print("\n========== RETO 4: VALIDACIONES ==========")

    print(validar_nivel(50))
    print(validar_nivel(150))
    print(validar_nivel(-10))

    print(sistema_ia_validado("Juan", 95, 90, True))
    print(sistema_ia_validado("Pedro", 120, 80, False))


# ============================================================
# SISTEMA INTERACTIVO
# ============================================================


def ejecutar_sistema():

    print("\n" + "=" * 50)
    print("       MINI IA - LABORATORIO SECRETO")
    print("=" * 50)

    nombre = input("\nIngrese su nombre: ")

    try:

        python = float(input("Ingrese su nivel de Python (0-100): "))

        matematicas = float(
            input("Ingrese su nivel de Matematicas (0-100): ")
        )

        experiencia = input(
            "Tiene experiencia en IA? (s/n): "
        ).strip().lower()

        if experiencia not in ("s", "n"):

            print("\nError: Debe responder s o n.")

            return

        experiencia = experiencia == "s"

        resultado = sistema_ia_validado(
            nombre=nombre,
            python=python,
            matematicas=matematicas,
            experiencia=experiencia
        )

        print(resultado)

    except ValueError:

        print("\nError: Debe ingresar valores numericos validos.")


# ============================================================
# MENU PRINCIPAL
# ============================================================


def menu_principal():

    while True:

        print("\n" + "#" * 55)
        print("              EVALUACION DE PYTHON")
        print("#" * 55)

        print("\n1. Ejecutar Mini IA")
        print("2. Probar calcular_nivel()")
        print("3. Probar evaluar()")
        print("4. Probar argumentos y valores por defecto")
        print("5. Ejecutar retos de programacion")
        print("6. Ejecutar todas las pruebas")
        print("7. Salir")

        print("\n" + "-" * 55)

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":

            ejecutar_sistema()

        elif opcion == "2":

            pruebas_calcular_nivel()

        elif opcion == "3":

            pruebas_evaluar()

        elif opcion == "4":

            pruebas_argumentos()

        elif opcion == "5":

            pruebas_retos()

        elif opcion == "6":

            pruebas_calcular_nivel()

            pruebas_evaluar()

            pruebas_argumentos()

            pruebas_retos()

        elif opcion == "7":

            print("\nFinalizando sistema...")

            break

        else:

            print("\nOpcion incorrecta. Intente nuevamente.")


# ============================================================
# PUNTO DE ENTRADA DEL PROGRAMA
# ============================================================


if __name__ == "__main__":

    menu_principal()