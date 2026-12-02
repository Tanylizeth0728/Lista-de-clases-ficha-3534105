def calcular_nivel (python, matematicas):
    promedio = (python + matematicas)/2
    return promedio
def evaluar (nivel, experiencia):
    if nivel >= 85 and experiencia:
        return "Acceso total"
    elif nivel >= 70:
        return "Acceso limitado"
    else:
        return"Acceso Denegado"
def sistemaiA (nombre, python, matematicas, experiencia=False):
    nivel = calcular_nivel(python,matematicas)
    resultado = evaluar(nivel,experiencia)
    return nombre + "tiene nivel" + str(nivel)  + "->" + resultado
        
print(sistemaiA(nombre="ana",python=80,matematicas=68,experiencia=True))
print(sistemaiA(nombre="david",python=70, matematicas=75))
print(sistemaiA(nombre="andres", python=50, matematicas=60))