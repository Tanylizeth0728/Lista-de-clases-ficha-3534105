import os
import runpy


RUTA_BASE = os.path.dirname(os.path.abspath(__file__))


def obtener_carpetas():

    carpetas = sorted([
        carpeta
        for carpeta in os.listdir(RUTA_BASE)
        if os.path.isdir(os.path.join(RUTA_BASE, carpeta))
    ])

    return carpetas


def obtener_archivos(carpeta):

    ruta_carpeta = os.path.join(RUTA_BASE, carpeta)

    archivos = sorted([
        archivo
        for archivo in os.listdir(ruta_carpeta)
        if archivo.endswith(".py")
    ])

    return archivos


def ejecutar_archivo(carpeta, archivo):

    ruta_archivo = os.path.join(RUTA_BASE, carpeta, archivo)

    try:
        print(f"\nEjecutando: {archivo}\n")

        runpy.run_path(ruta_archivo, run_name="__main__")

    except Exception as error:
        print(f"\nError al ejecutar el archivo: {error}")


def menu_archivos(carpeta):

    archivos = obtener_archivos(carpeta)

    if not archivos:
        print("\nEsta carpeta no contiene archivos Python.")
        return

    while True:


        print("\n" + "=" * 50)
        print(f"          ARCHIVOS DE: {carpeta}")
        print("=" * 50)
        print("\n")

        for indice, archivo in enumerate(archivos, start=1):
            print(f"{indice}. {archivo}")

        print("-" * 50)
        print("0. Regresar")
        print("=" * 50)

        opcion = input("\nSeleccione un archivo: ").strip()

        if opcion == "0":
            break

        if opcion.isdigit() and 1 <= int(opcion) <= len(archivos):

            archivo = archivos[int(opcion) - 1]

            ejecutar_archivo(carpeta, archivo)

            input("\nPresione ENTER para continuar...")

        else:
            print("\nOpción inválida. Intente nuevamente.")


def menu_principal():

    carpetas = obtener_carpetas()

    while True:

        print("\n" + "=" * 50)
        print("               MENU PRINCIPAL")
        print("=" * 50)
        print("\n")

        for indice, carpeta in enumerate(carpetas, start=1):
            print(f"{indice}. {carpeta}")

        print("\n")
        print("0. Salir")
        print("\n")
        print("=" * 50)

        opcion = input("\nSeleccione una carpeta: ").strip()

        print("\n")

        if opcion == "0":
            print("\nFinalizando programa...")
            break

        if opcion.isdigit() and 1 <= int(opcion) <= len(carpetas):

            carpeta = carpetas[int(opcion) - 1]

            menu_archivos(carpeta)

        else:
            print("\nOpción inválida. Intente nuevamente.")


if __name__ == "__main__":
    menu_principal()