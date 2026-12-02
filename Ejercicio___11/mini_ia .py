def calcular_nivel(python, matematicas):
    nivel = (python + matematicas) / 2
    return nivel

def decidir_acceso(nivel, experiencia):
    if nivel >= 85 and experiencia == True:
        return "Acceso Total al laboratorio"
    elif nivel >= 70:
        return "Acceso Limitado"
    else:
        return "Acceso Denegado"

def mostrar_resultado(nombre, nivel, resultado):
    print("--- RESULTADO DE LA IA ---")
    print("Candidato:", nombre)
    print("Nivel general:", nivel)
    print("Decisión:", resultado)

# Programa principal
nombre = input("Ingrese su nombre: ")
python = int(input("Nivel de Python (0 a 100): "))
matematicas = int(input("Nivel de Matemáticas (0 a 100): "))
respuesta = input("¿Tiene experiencia en proyectos de IA? (si/no): ")

if respuesta == "si":
    experiencia = True
else:
    experiencia = False

nivel = calcular_nivel(python, matematicas)
resultado = decidir_acceso(nivel, experiencia)
mostrar_resultado(nombre, nivel, resultado)