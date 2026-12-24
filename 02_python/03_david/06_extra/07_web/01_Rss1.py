import os
import feedparser
from openpyxl import Workbook

if __name__ == "__main__":
    url1 = 'https://rss.dw.com/rdf/rss-en-all'

    datos_rss = feedparser.parse(url1)

    wb1 = Workbook()
    sheet1 = wb1.active
    indice = 1

    for dato in datos_rss.entries:
        print(f'{dato.title}')
        #print(f'{dato.description}')
        print(f'{dato.link}')

        sheet1[f'A{indice}'] = dato.title
        sheet1[f'B{indice}'] = dato.link

        indice+=1

    wb1.save(r'C:\Users\dguai\OneDrive\Documents\GitHub\python_09-01_2025\02_python\03_david\06_extra\07_web\archivos\Noticias.xlsx')   