def calcular_nivel(python, matematicas):
    nivel = (python + matematicas) / 2
    return nivel

def evaluar(nivel, experiencia):
    if nivel >= 85 and experiencia:
        return "Acceso Total"
    elif nivel <= 70:
        return "Acceso Limitado"
    else:
        return "Acceso Denegado"
def sistema_ia(nombre, python, matematicas, experiencia=False):
    nivel = calcular_nivel(python, matematicas)
    resultado = evaluar(nivel, experiencia)
    mensaje = f"{nombre}, tu nivel general es {nivel:.1f}. Resultado: {resultado}."
    return mensaje
print
nombre = input("Escribe el nombre del candidato: ")
python = float(input("Nivel de Python (0 a 100): "))
matematicas = float(input("Nivel de Matematicas (0 a 100): "))
experiencia_texto = input ("Tiene experiencia en proyectos de IA? (si/no:)").strip().lower()

if python < 0 or python > 100 or matematicas < 0 or matematicas > 100:
    print("Error: las notas deben estar entre 0 y 100.")

elif experiencia_texto == "si":
    print(sistema_ia(
        nombre=nombre,
        python=python,
        matematicas=matematicas,
        experiencia=True
    ))
elif experiencia_texto=="no" or experiencia_texto=="":
    print(sistema_ia(
        nombre=nombre,
        python=python,
        matematicas=matematicas
    ))

else:
    print("Error: escribe si o no para indicar la experiencia.")