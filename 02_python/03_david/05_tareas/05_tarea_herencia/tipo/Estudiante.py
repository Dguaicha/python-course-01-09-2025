"""
Hereda Persona

matricula
nota_promedio

"""
from base.Persona import Persona

class Estudiante(Persona):

    matricula = ""
    nota_promedio = 0.0

    def __init__(self, cedula, nombre, apellido, matricula, nota_promedio):
        super().__init__(cedula, nombre, apellido)
        self.matricula = matricula
        self.nota_promedio = nota_promedio

    def __str__(self):
        return f"{super().__str__()} - {self.matricula} - {self.nota_promedio}"