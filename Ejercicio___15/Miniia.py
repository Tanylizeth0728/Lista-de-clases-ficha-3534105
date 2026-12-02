def calcular_nivel(python, matematicas):
    return (python + matematicas) / 2


def evaluar(nivel, experiencia):
    if nivel >= 85 and experiencia:
        return "Acceso Total al laboratorio"
    elif nivel >= 70:
        return "Acceso Limitado"
    else:
        return "Acceso Denegado"


def sistema_ia(nombre, python, matematicas, experiencia=False):
    nivel = calcular_nivel(python, matematicas)
    estado = evaluar(nivel, experiencia)
    return f"{nombre} -> Promedio: {nivel} | Estado: {estado}"


# Pruebas con keyword arguments
print(sistema_ia(nombre="Tanya", python=90, matematicas=88, experiencia=True))
