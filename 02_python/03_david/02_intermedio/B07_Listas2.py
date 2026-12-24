def calcularAreas(lista):
    areas = []
    for lado in lista:
        area = lado * lado
        areas.append(area)
    return areas
  
if __name__ == "__main__":
  print('----------- Calcular Areas -----------')
  lados = [5, 10, 15]
  print(lados)
  
  areas = calcularAreas(lados)
  print(areas)
  print('----------- List Comprehensions -----------')
  areas2 = [lado * lado for lado in lados]
  
  print(areas2)
  print('----------- Slicing -----------')
  print(lados[1:3])
  print(lados[:2])
  print(lados[1:])  
  print(lados[:])
  print(lados[::2])
  print(lados[::3])
  print(lados + [20, 25, 30]) 
  print(lados * 3)
  print(len(lados))
  print(max(lados))
  print(min(lados))
  print(sum(lados))
  print(sorted(lados))
  print(sorted(lados, reverse=True))
  print(lados.index(10))
  print(lados.count(5))
  lados.append(20)
  print(lados)
  lados.insert(1, 7)
  print(lados)
  lados.remove(15)
  print(lados)
  ultimo = lados.pop()
  print(ultimo)
  print(lados)
  lados.clear()
  print(lados)
  
  