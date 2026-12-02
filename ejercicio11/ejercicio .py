class AhorroPersonal:

    def _init_(self, saldoInicial):
        self.saldoInicial = saldoInicial

    def agregarInteres(self, tasa):
        self.saldoInicial += self.saldoInicial * tasa / 100

    def previsionAnual(self):
        return self.saldoInicial * 1.05


ahorro = AhorroPersonal(100000)

ahorro.agregarInteres(5)

print("Saldo con interés:", ahorro.saldoInicial)
print("Previsión anual:", ahorro.previsionAnual())