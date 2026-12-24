import numpy as np

if __name__ == "__main__":
    numeros1 = [1,2,3,4,5,6,7,8,9,10,11,12]
    print(type(numeros1))

    numeros2 = np.array(numeros1)
    print(type(numeros2))

    redimensionar1 = numeros2.reshape(4,3)

    print(numeros2)
    print(redimensionar1)
