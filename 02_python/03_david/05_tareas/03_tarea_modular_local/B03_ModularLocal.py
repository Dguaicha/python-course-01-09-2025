"""
============== RECTANGULO ============
lado
alto

perimetro
area

Path: python_09-01_2025\02_python\01_instructor\02_intermedio\B03_ModularLocal.py
"""

def asignarValores():
    lado = 5
    alto = 3
    return [lado, alto]

def procesarCalculos(lado, alto):
    perimetro = 2 * (lado + alto)
    area = lado * alto
    return perimetro, area

def imprimirResultados(lado, alto, perimetro, area):
    print(f"Lado = {lado} Alto = {alto} Perímetro = {perimetro} Área = {area}")

if __name__ == "__main__":
    lado = 0
    alto = 0
    perimetro = 0
    area = 0
    valores = []

    valores = asignarValores()
    lado, alto = valores

    perimetro, area = procesarCalculos(lado, alto)

    imprimirResultados(lado, alto, perimetro, area)