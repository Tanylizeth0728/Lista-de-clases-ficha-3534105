def calcular_nivel(python, matematicas):
    nivel = (python + matematicas) / 2
    return nivel

def tomar_decision(nivel, experiencia):
    if nivel >= 85 and experiencia:
        return "Acceso Total al laboratorio"
    elif nivel >= 70:
        return "Acceso Limitado"
    else:
        return "Acceso Denegado"

def mostrar_resultado(nivel, decision):
    print(" RESULTADO DE LA EVALUACIÓN ")
    print("Nivel general:", nivel)
    print("Decisión de la IA:", decision)

print("MINI IA QUE DECIDE TU FUTURO")

python = float(input("Nivel de Python (0 a 100): "))
matematicas = float(input("Nivel de Matemáticas (0 a 100): "))

respuesta = input("¿Tiene experiencia en IA? (si/no): ")
experiencia = respuesta.lower() == "si"

if 0 <= python <= 100 and 0 <= matematicas <= 100:
    nivel = calcular_nivel(python, matematicas)
    decision = tomar_decision(nivel, experiencia)
    mostrar_resultado(nivel, decision)
else:
    print("Error: los niveles deben estar entre 0 y 100.")