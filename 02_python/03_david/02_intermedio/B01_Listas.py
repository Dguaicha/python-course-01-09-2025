if __name__ == "__main__":  
  
  print('------------------COMIDAS----------------------')
  
  comidas = ['Arepa','Empanada','Tamal','Cachapa']
  comidas.append('Tequeño')
  print(type(comidas))
  print(comidas)  
  print('Comida tipica de Venezuela: ',comidas[0])
  
  for comidax in comidas:
      print(comidax)
      
  print('------------------ FRUTAS ----------------------')
  
  frutas = []
  frutas.append('Pera')
  frutas.append('Manzana')
  frutas.append('Banano')
  print(type(frutas))
  print(frutas)
  print('Fruta tipica de Venezuela: ',frutas[0])

  for frutax in frutas:
      print(frutax)
