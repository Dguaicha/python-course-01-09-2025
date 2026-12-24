#variable
comidas = ['pizza', 'hamburguesa', 'perro caliente']

#Funcion

def CalcularArea(base, altura):
    area = base * altura
    return area
  
#clase
class Vehiculo:
    marca = ''
    modelo = ''
    anio = 0

    def __init__(self, marca, modelo, anio):
        self.marca = marca
        self.modelo = modelo
        self.anio = anio

    def mostrarInfo(self):
        print(f'Marca: {self.marca}, Modelo: {self.modelo}, Año: {self.anio}')