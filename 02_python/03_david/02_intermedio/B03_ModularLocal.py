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
if __name__ == "__main__":
    # nombre = valor
    # Variable Globales
    # 1) Declarar Variables

    lado = 0
    alto = 0
    perimetro = 0.0
    area = 0.0
    valores = []
    
    valores = asignarValor()
    
    # Destructuring
    lado, alto = valores
    """
    lado=valores[0]
    alto=valores[1]
    """
    #print(valores)
    #print(lado)  
    perimetro,area = procesarCalculos(lado,alto)
    imprimirResultados(lado, alto, perimetro,area)
    # imprimirResultados(lado, alto, perimetro,area)
    # imprimirResultados(lado, alto, perimetro,area)  