def calcular_nivel(python, matematicas):
    promedio = (python + matematicas)/2
    return promedio

def evaluar(nivel, experiencia):
    if nivel >= 85 and experiencia == True:
        return "acceso total"
    elif nivel  >= 70:
        return "acceso limitado"
    else:
        return "acceso denegado"
    
def sistema_ia (nombre, python, matematicas, experiencia=False):
    nivel = calcular_nivel(python, matematicas)
    acceso = evaluar(nivel, experiencia)
    return f"{nombre} tu nivel es {nivel} y tu resultado es {acceso}"

print(sistema_ia(nombre="santiago", python=90, matematicas=95, experiencia= True))
print(sistema_ia(nombre="ana", python=80, matematicas=70))
print(sistema_ia(nombre="danna", python=40, matematicas=50, experiencia= True))