def calcular_nivel(python, mate):
    return (python + mate) / 2

def tomar_decision(nivel, experiencia):
    if nivel >= 85 and experiencia:
        return "TIENES ACCESO (Total al laboratorio)"
    elif nivel >= 70:
        return "TIENES ACCESO (Limitado)"
    return "NO TIENES ACCESO"

def mensaje_final(nombre, nivel, decision):
    print("Estudiante:", nombre)
    print("Nota:", nivel)
    print("Estado:", decision)

nivel = calcular_nivel(90, 85)
decision = tomar_decision(nivel, True)
mensaje_final("camilo cuchillo ", nivel, decision)
