import logging

def calcularDivision(dividendo,divisor):

    if dividendo == 100:
        raise Exception('No puede ser valor 100')
    
    #if dividendo < divisor:
    #    raise Exception('dividendo No puede ser menor a divisor')

    resultado = dividendo / divisor

    return resultado

def configuracionLogging():
    logging.basicConfig(filename=r'C:\Users\CETEC-CTRL-LAB9\Documents\GitHub\python_09-01_2025\02_python\01_instructor\03_avanzado\05_excepciones\logs\Excepciones.log',
                        filemode='a',                        
                        format='%(name)s - %(levelname)s - %(message)s')
    
if __name__ == "__main__":

    configuracionLogging()
    
    try:

        resultado = calcularDivision(5,100)

        print(f'Resultado = {resultado}')

        paises = ['Venezuela','Colombia','Ecuador','Peru']

        print(paises[1])

    except Exception as e:

        print('Se ha producido algun error, comuniquese con administrador...')    

        logging.critical('Ocurrio algun error: '+str(e))


        #print(e)

        # Envio Mail
        # Guardar en Archivo de Text
        # Logging