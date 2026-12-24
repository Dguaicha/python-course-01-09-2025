from base.General import comidas, CalcularArea, Vehiculo  

if __name__ == "__main__":
  
  vehiculos =[]
  
  print('------------------- CLASE VEHICULO  -----------------')
  vehiculo1 = Vehiculo('Toyota', 'Corolla', 2020)
  vehiculo1.mostrarInfo()
  vehiculos.append(vehiculo1)

  vehiculo2 = Vehiculo('Honda', 'Civic', 2019)
  vehiculo2.mostrarInfo()
  vehiculos.append(vehiculo2)

  print('------------------- IMPRIMIR VEHICULOS -----------------')
  for vehiculo in vehiculos:
      vehiculo.mostrarInfo()
      
  print('------------------- FUNCION CalcularArea  -----------------')
  area = CalcularArea(5, 10)
  print(f'El area es: {area}')
  
  print('------------------- VARIABLE comidas  -----------------')
  print(comidas)
  comidas.append('sushi')
  print(comidas)
