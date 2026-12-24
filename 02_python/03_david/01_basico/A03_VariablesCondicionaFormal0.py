if __name__ == "__main__":
  
  calificacion = 4.0
  nota = '' # ABCD
  
  if calificacion >= 7.5:
    nota='A'
  else:
    if calificacion >= 5.0:
      nota='B'
    else:
      if calificacion >= 2.5:
        nota='C'
      else:
        nota='D'  
        
  print(nota)
  