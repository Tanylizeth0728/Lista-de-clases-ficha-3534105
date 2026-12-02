def calcular_nivel(python, matematicas):
    promedio = (python + matematicas) / 2 
    return promedio 

def evaluar(nivel, experiencia):    

    if nivel >= 85 and experiencia :
        return "Accesos total"
    elif nivel >= 70:
        return "acceso limitado"
    else:
        return "acceso denegado"  

def sistema_ia(nombre, python, matematicas, experiencia = False):
    nivel = calcular_nivel(python, matematicas)
    resultado = evaluar(nivel, experiencia)
    return nombre + "su nivel es: " + str(nivel) + resultado

print(sistema_ia(nombre='andres: ', python=90, matematicas=75, experiencia=True))