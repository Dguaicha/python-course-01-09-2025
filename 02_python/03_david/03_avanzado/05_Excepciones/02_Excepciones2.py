import logging

def calcularDivision(dividendo,divisor):
    resultado = dividendo / divisor

    return resultado

def configuracionLogging():
    logging.basicConfig(filename=r'C:\Users\CETEC-CTRL-LAB9\Documents\GitHub\python_09-01_2025\02_python\01_instructor\03_avanzado\05_excepciones\logs\Excepciones.log',
                        filemode='a',                        
                        format='%(name)s - %(levelname)s - %(message)s')
    
if __name__ == "__main__":

    configuracionLogging()
    
    try:

        resultado = calcularDivision(10,5)

        print(f'Resultado = {resultado}')

        paises = ['Venezuela','Colombia','Ecuador','Peru']

        print(paises[10])

    except Exception as e:

        print('Se ha producido algun error, comuniquese con administrador...')    

        logging.critical('Ocurrio algun error: '+str(e))


        #print(e)

        # Envio Mail
        # Guardar en Archivo de Text
        # Logging
    else:
        print('Ejecusion Normal....')

    finally:
        print('SIEMPRE se ejecuta....')
        # Cerrar conexion Base Datos
        # Cerrar Archivo
        # Liberar Memoria