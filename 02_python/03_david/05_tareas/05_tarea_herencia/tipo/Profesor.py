"""
Hereda Persona

materia
anios_servicio

"""
from base.Persona import Persona

class Profesor(Persona):
    materia = ""
    anios_servicio = 0

    def __init__(self, cedula, nombre, apellido, materia, anios_servicio):
        super().__init__(cedula, nombre, apellido)
        self.materia = materia
        self.anios_servicio = anios_servicio

    def __str__(self):
        return f"{super().__str__()} - {self.materia} - {self.anios_servicio}"
      