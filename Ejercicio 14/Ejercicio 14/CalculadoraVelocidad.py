def calcularVelocidadMedia(distancia, tiempo):
    if tiempo <= 0:
        return "El tiempo debe ser mayor que cero"

    velocidad = distancia / tiempo
    return velocidad