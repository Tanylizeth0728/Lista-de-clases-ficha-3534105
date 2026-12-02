class ConvertidorMedidas:
    
  def __init__(self, metros):
    self.metros = metros

  def aCentimetros(self):
    cm = self.metros * 100
    return cm

  def aKilometros(self):
    km = self.metros / 1000
    return km


metros = float(input("Ingrese los metros: "))
conv = ConvertidorMedidas(metros)

res_cm = conv.aCentimetros()
res_km = conv.aKilometros()

print("En centimetros es:", res_cm)
print("En kilometros es:", res_km_)
