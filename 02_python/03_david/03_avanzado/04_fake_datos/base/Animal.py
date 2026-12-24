class Animal:
  
    Sangre = ""
    especie = ""
    edad = 0  
    
    def __init__(self, especie, edad):
        self.especie = especie
        self.edad = edad

    def MostrarTipoDeSangre(self):
        self.Sangre = "Desconocido"
        print(f"Tipo de sangre: {self.Sangre}")

    def __str__(self):
        return f"{self.especie}, {self.edad} anios"