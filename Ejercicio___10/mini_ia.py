def calcular_nivel_(python,matematicas):
    promedio = python + matematicas / 2
    return promedio
def evaluar(nivel, exoeriencia):
    if nivel >=85 and exoeriencia == True:
        return 'acceso total'
    elif nivel >=70:
        return'acceso limitado'
    else:
        return 'acceso denegado'
def sistema_ia(nombre, python,matematicas,experiencia= False):
    nivel = calcular_nivel_(python, matematicas)
    resultado = evaluar (nivel, experiencia)
    mensaje = (f'el candidato{nombre}tiene promedio{nivel} y su resultado es{resultado}')
    return mensaje
print(sistema_ia('danna',  90, 85, True))
print(sistema_ia('pepito',  75, 43, True))
print(sistema_ia('chavela',  56, 32, True))