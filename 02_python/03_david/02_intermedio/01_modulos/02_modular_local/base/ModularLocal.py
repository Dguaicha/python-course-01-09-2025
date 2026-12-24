def asignarValor():
    lado = 5
    alto = 10
    
    return [lado, alto]

def procesarCalculos(ladop,altop):
    perimetro = 2 * (ladop + altop)
    area = ladop * altop
    return [perimetro,area] 
  
def imprimirResultados(ladop,altop,perimetrop,areap):
    print(f'El perimetro del rectangulo de lado {ladop} y alto {altop} es: {perimetrop}')
    print(f'El area del rectangulo de lado {ladop} y alto {altop} es: {areap}')
