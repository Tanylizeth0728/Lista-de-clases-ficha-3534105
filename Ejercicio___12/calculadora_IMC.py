def calculadora_IMC(peso,altura):
    IMC=peso/(estatura**2)
    print(IMC)
    if peso < 18.5:
        print("Peso bajo")
    elif peso < 25.0:
        print("Peso normal")
    elif peso < 30.0:
        print("Sobrepeso")
    else:
        print("Obesidad grado I")

peso = float(input("ingrese peso en kg: "))
estatura=float(input("ingrese estatura en m: "))

calculadora_IMC(peso, estatura)