"""
============== RECTANGULO ============
lado
alto

perimetro
area

Path: python_09-01_2025\02_python\01_instructor\03_avanzado\02_funcional\01_RectanguloFuncional.py
"""

def RectanguloFuncional(lado, alto):
    perimetro = 0.0
    area = 0.0

    def calcularPerimetroArea():
        nonlocal perimetro, area
        perimetro = 2 * (lado + alto)
        area = lado * alto

    def mostrarResultados():
        print(f'Lado = {lado} Alto = {alto} Perimetro = {perimetro} Area = {area}')

    def getPerimetro():
        return perimetro

    def getArea():
        return area

    def getLadoF():
        return lado
    
    def setLadoF(ladox):
        nonlocal lado

        lado = ladox

        return lado
    
    return [calcularPerimetroArea, mostrarResultados, getPerimetro, getArea,getLadoF,setLadoF]


if __name__ == "__main__":
    print('------------------- RECTANGULO FUNCIONAL -----------------')
    # Destructuring
    calcular, mostrar, getPerimetro, getArea,getLado,setLado = RectanguloFuncional(5, 3)

    calcular()
    mostrar()

    print("Perimetro:", getPerimetro())

    print('-------------- Cambiar Valor Base Manualmente (parametro) ------------')

    print(getLado())

    setLado(105)

    print(getLado())

    calcular()
    mostrar()