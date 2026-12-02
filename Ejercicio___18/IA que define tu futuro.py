def calcular_nivel(python, matematicas):
    return (python + matematicas) / 2


def evaluar(nivel, experiencia):
    if nivel >= 85 and experiencia:
        return "Acceso Total"
    elif nivel >= 70 and experiencia:
        return "Acceso limitado"
    else:
        return "Acceso denegado"


def sistema_IA(nombre, python, matematicas, experiencia=False):
    nivel = calcular_nivel(python, matematicas)
    estado = evaluar(nivel, experiencia)
    return f"{nombre} (Nivel:{nivel:.1f}) -> {estado}"


nombre = input("INGRESE SU NOMBRE: ")
python = float(input("Registre un valor de 0 a 100 en conocimientos de Python: "))
matematicas = float(input("Registre un valor de 0 a 100 en conocimientos de matematicas: "))
exp_texto = input("Tiene experiencia en Inteligencia Artificial IA (s/n): ").strip().lower()
experiencia = exp_texto in ("s", "si", "sí")

resultado_1 = sistema_IA(nombre, python, matematicas, experiencia)
resultado_2 = sistema_IA(nombre, python, matematicas, experiencia)
resultado_3 = sistema_IA(nombre, python, matematicas, experiencia)

print(resultado_1)
print(resultado_2)
print(resultado_3)