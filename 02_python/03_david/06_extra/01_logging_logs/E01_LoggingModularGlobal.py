import os
import logging
# nombre = valor
# Variable Globales
# 1) Declarar Variables

producto = ''
cantidad = 0
precio = 0.0
total = 0.0

def asignarValores():
    global producto,cantidad,precio,total
    # 2) Asignar Valores Variables

    producto = 'Mouse'
    cantidad = 7
    precio = 5.5

    logging.warning(f'asignarValores: Valores {producto} {cantidad}')

def procesarCalculos():
    global producto,cantidad,precio,total  

    # 3) Procesar Calculos
    total = cantidad * precio 

    logging.error(f'procesarCalculos: Valores {producto} {cantidad}')

def imprimirResultados():
    global producto,cantidad,precio,total

    # 4) Imprimir Resultados
    # cantidad = 'Valores'

    print(type(producto))
    print(type(cantidad))
    print(type(precio))

    print('Producto = ',producto,' Total =',total)

    print(f'Producto = {producto} Total = {total}')

    logging.critical(f'imprimirResultados: Valores {producto} {cantidad}')


if __name__ == "__main__":  

    # Ensure the logs directory exists
    os.makedirs('./02_python/03_david/06_extra/01_logging_logs/logs', exist_ok=True)

    logging.basicConfig(filename='./02_python/03_david/06_extra/01_logging_logs/logs/ModularGlobalLog.log',
                        filemode='a',                        
                        format='%(name)s - %(levelname)s - %(message)s')
    
    #1)
    asignarValores()

    #2)
    procesarCalculos()

    #3)
    imprimirResultados()

    # imprimirResultados()
    # imprimirResultados()
    # imprimirResultados()
