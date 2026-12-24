import base.General as gen

if __name__ == "__main__":
  
  vehiculos =[]
  
  print('------------------- CLASE VEHICULO  -----------------')
  vehiculo1 = gen.Vehiculo('Toyota', 'Corolla', 2020)
  vehiculo1.mostrarInfo()
  vehiculos.append(vehiculo1)

  vehiculo2 = gen.Vehiculo('Honda', 'Civic', 2019)
  vehiculo2.mostrarInfo()
  vehiculos.append(vehiculo2)

  print('------------------- IMPRIMIR VEHICULOS -----------------')
  for vehiculo in vehiculos:
      vehiculo.mostrarInfo()
      
  print('------------------- FUNCION CalcularArea  -----------------')
  area = gen.CalcularArea(5, 10)
  print(f'El area es: {area}')
  
  print('------------------- VARIABLE comidas  -----------------')
  print(gen.comidas)
  gen.comidas.append('sushi')
  print(gen.comidas)
