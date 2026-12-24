r"""
============== PERSONA (ESTUDIANTE,PROFESOR) ============

Referencia: Figura (Cuadrado,Rectangulo)
Path: python_09-01_2025\02_python\01_instructor\03_avanzado\03_clases_objetos\01_herencia\x.py
"""
from tipo.Estudiante import Estudiante
from tipo.Profesor import Profesor
from base.Persona import Persona

if __name__ == "__main__":
    
    print('------------------- PERSONA (ESTUDIANTE,PROFESOR) -----------------')

    # Persona = Clase Auxiliar
    #persona1 = Persona(1234, "Luis", "Lopez")
    #print(persona1)

    estudiante1 = Estudiante(5678, "Ana", "Gomez", "2021001", 4.5)
    print(estudiante1)

    profesor1 = Profesor(9101, "Carlos", "Pérez", "Matematicas", 10)
    print(profesor1)