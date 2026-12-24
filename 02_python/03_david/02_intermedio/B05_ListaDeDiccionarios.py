if __name__ == "__main__":
  
  rectangulos = []
  
  rectangulo1 = {
      'base': 5,
      'altura': 3,
      'area': 0.0,
      'perimetro': 0.0
  }
  
  rectangulos.append(rectangulo1)
  
  rectangulo2 = {
      'base': 7,
      'altura': 4,
      'area': 0.0,
      'perimetro': 0.0
  }
  

  rectangulos.append(rectangulo2)

  rectangulo3 = {
      'base': 6,
      'altura': 2,  
      'area': 0.0,
      'perimetro': 0.0
  }

  rectangulos.append(rectangulo3)

  for rectangulo in rectangulos:
      rectangulo['area'] = rectangulo['base'] * rectangulo['altura']
      rectangulo['perimetro'] = 2 * (rectangulo['base'] + rectangulo['altura'])

  for rectangulo in rectangulos:
      print(f"Rectangulo: {rectangulo['base']} x {rectangulo['altura']}")
      print(f"Area: {rectangulo['area']}")
      print(f"Perimetro: {rectangulo['perimetro']}")