from base.Animal import Animal 

class Reptil(Animal):
  
    caracteristicas = ""
    
    def __init__(self, especie, edad, caracteristicas):
        super().__init__(especie, edad)
        self.Sangre = 'Fria'
        self.especie = especie
        self.edad = edad  
        self.caracteristicas = caracteristicas

    def MostrarTipoDeSangre(self):
        super().MostrarTipoDeSangre()

    def __str__(self):
        return f"{super().__str__()} - Caracteristicas: {self.caracteristicas} - Tipo de sangre: {self.MostrarTipoDeSangre()}"