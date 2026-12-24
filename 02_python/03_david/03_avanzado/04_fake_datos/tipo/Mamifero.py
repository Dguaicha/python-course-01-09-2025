from base.Animal import Animal

class Mamifero(Animal):

    
    caracteristicas = ""
    
    def __init__(self, especie, edad, caracteristicas):
        super().__init__(especie, edad)
        self.especie = especie
        self.edad = edad
        self.caracteristicas = caracteristicas
        self.Sangre = 'Caliente'

    def MostrarTipoDeSangre(self):
        super().MostrarTipoDeSangre()

    def __str__(self):
        return f"{super().__str__()} - Caracteristicas: {self.caracteristicas} - Tipo de sangre: {self.MostrarTipoDeSangre()}"