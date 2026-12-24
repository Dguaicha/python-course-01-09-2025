import os
import math

opcion = -1

def mostrarOpciones():
    global opcion

    print('1.- Mostrar PI')
    print('2.- Mostrar Potencia')
    print('0.- Salir')

    opcion = input('Ingrese una opcion: ')
    opcion = int(opcion)

def ejecutarMostrarPI():
    print('PI =',math.pi)

def ejecutarMostrarPotencia():
    base = input('Ingrese Base: ')
    base = int(base)

    exponente = input('Ingrese Exponente: ')
    exponente = int(exponente)

    resultado = pow(base,exponente)

    print('Resultado = ',resultado)


if __name__ == "__main__":

    while True:
        
        os.system('clear')

        mostrarOpciones()

        match opcion:

            case 0:
                break

            case 1:
                ejecutarMostrarPI()

            case 2:
                ejecutarMostrarPotencia()

            case _:
                print('No existe esta opcion')

        input('Clic Enter ....')

    print('El Programa ha Terminado....')