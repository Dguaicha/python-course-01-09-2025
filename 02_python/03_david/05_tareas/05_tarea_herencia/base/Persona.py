"""
cedula
nombre
apellido
"""
class Persona:

    cedula = ""
    nombre = "" 
    apellido = "" 
  
    def __init__(self, cedula, nombre, apellido):
        self.cedula = cedula
        self.nombre = nombre
        self.apellido = apellido

    def __str__(self):
        return f"{self.cedula} - {self.nombre} {self.apellido}"
      