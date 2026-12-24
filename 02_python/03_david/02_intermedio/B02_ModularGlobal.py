#1) declarar variables

lado = 0.0
alto=0.0
area = 0.0
perimetro = 0.0

def assignarValores():
    global lado,alto,area,perimetro
    #2) asignar valores variables

    lado = 5.0
    alto = 3.0
    
def procesarCalculos():
    global lado,alto,area,perimetro

    #3) procesar calculos
    area = lado * alto
    perimetro = 2 * (lado + alto)
    
def imprimirResultados():
    global lado,alto,area,perimetro

    #4) imprimir resultados
    print(f'El area del rectangulo es: {area}')
    print(f'El perimetro del rectangulo es: {perimetro}') 
    



if __name__ == "__main__":
    #1)
    assignarValores()

    #2)
    procesarCalculos()

    #3)
    imprimirResultados()

    # imprimirResultados()
    # imprimirResultados()
    # imprimirResultados()