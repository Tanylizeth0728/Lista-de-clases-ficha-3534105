# retorna el promedio
def calcular_nivel(python: float, matematicas: float):
    prom = python + matematicas/2
    return prom
#evaluar al aspirante
def evaluar(nivel : float , experiencia : bool):
    if nivel >= 85 and experiencia == True:
        acc = ("Acceso Total")
    elif nivel >= 70:
        acc = ("Acceso Limitado")
    else:
        acc = ("acceso denegado")
    return acc
#resultado o mensaje final
def sistema_ia(nombre, python, matematicas, experiencia=False):
    prom = calcular_nivel(python, matematicas)
    acc = evaluar(prom, experiencia)
    resultado = (f"el usuario {nombre} tiene nivel {prom} y tiene {acc} ")
    return resultado
nombre = input("digite su nombre: ")
while True:
    try:
        python = float(input("ingrese el nivel de python: "))
        if python < 0 :
            print("el nivel no puede ser menor a cero")
        elif python > 100:
            print("el nivel no puede ser mayor a cien")
        else:
            break
    except ValueError:
        print("dijite un dato valido por favor")
while True:
    try:
        matematicas = float(input("ingrese el nivel de Matematicas: "))
        if matematicas < 0 :
            print("el nivel no puede ser menor a cero")
        elif matematicas > 100:
            print("el nivel no puede ser mayor a cien")
        else:
            break
    except ValueError:
        print("dijite un dato valido por favor")
        
while True:
    print("tiene experiencia en ia")
    print("1. si")
    print("2. no")
    experiencia = min(input("escoja una opcion del 1 al 2: "))
    match experiencia:
        case "1"| "si" | "s"| "true":
            experiencia = True
            break
        case "2"| "no" | "n"| "false":
            experiencia = False
            break
        case _:
            print("opcion no valida")
resultado = sistema_ia(nombre, python, matematicas, experiencia)
print(resultado)