import requests
from openpyxl import Workbook

if __name__ == "__main__":
    url_api = 'https://rickandmortyapi.com/api/character/'

    # Texto
    response1 = requests.get(url_api)

    # Python Json
    datos_json = response1.json()

    wb1 = Workbook()
    sheet1 = wb1.active
    indice = 1

    for dato in datos_json.get('results',[]):
        id = dato.get('id')
        name = dato.get('name')
        species = dato.get('species')

        print(f'{id} {name} {species}')

        sheet1[f'A{indice}'] = id
        sheet1[f'B{indice}'] = name
        sheet1[f'C{indice}'] = species

        indice+=1

    wb1.save(r'C:\Users\dguai\OneDrive\Documents\GitHub\python_09-01_2025\02_python\03_david\06_extra\07_web\archivos\Serie.xlsx')   
    
"""import requests

if __name__ == "__main__":
    url_api = 'https://rickandmortyapi.com/api/character/'
    response1 = requests.get(url_api)
    datos_json = response1.json()

    with open(r'C:\Users\dguai\OneDrive\Documents\GitHub\python_09-01_2025\02_python\03_david\06_extra\07_web\archivos\Serie.txt', 'w', encoding='utf-8') as filex:
        for dato in datos_json.get('results', []):
            id = dato.get('id')
            name = dato.get('name')
            species = dato.get('species')
            line = f'{id}\t{name}\t{species}\n'
            filex.write(line)
"""