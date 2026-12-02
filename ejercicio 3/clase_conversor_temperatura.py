class ConversorTemperatura:
    def __init__(self, celsius: float):
        self.celsius = celsius

    def aFahrenheit(self) -> float:
        return (self.celsius * 9 / 5) + 32

    def aKelvin(self) -> float:
        return self.celsius + 273.15

if __name__ == "__main__":
    temp = ConversorTemperatura(25.0)

    print(f"Celsius: {temp.celsius} °C")
    print(f"Fahrenheit: {temp.aFahrenheit():.2f} °F")
    print(f"Kelvin: {temp.aKelvin():.2f} K")