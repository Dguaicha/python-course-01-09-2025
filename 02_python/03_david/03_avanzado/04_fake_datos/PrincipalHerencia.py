from tipo.Mamifero import Mamifero
from tipo.Reptil import Reptil

import time
from faker import Faker

if __name__ == "__main__":  
  
    animales = []
    fake1 = Faker()

    print(f'Ingresando Mamiferos')

    print("===========MAMIFEROS============")

    for x in range(10):  
        mamifero1= Mamifero("perro", fake1.random_digit_above_two(), ['carnivoro', 'tiene pelo'])
        #mamifero1.mostrarDatos()

        animales.append(mamifero1)

    #print(mamifero1)

    time.sleep(3)
    print("===========REPTILES==========")
    print(f'Ingresando Reptiles')
    
    for x in range(10):
        reptil1= Reptil("Cocodrilo", fake1.random_digit_above_two(), ['carnivoro', 'tiene escamas'])
        #reptil1.mostrarDatos()
        animales.append(reptil1)

    #print(reptil1)

    time.sleep(3)
    print("===========ANIMALES==========")
    print(f'Mostar Animales')

    for animalx in animales:
        print(animalx)