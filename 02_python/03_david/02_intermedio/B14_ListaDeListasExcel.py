from openpyxl import Workbook

if __name__ == "__main__":

    wb1 = Workbook()

    sheet1 = wb1.active

    print('------------------ FACTURA ----------------------')

    facturas = []

    factura1 = [1,'Mouse',5,7,0.0]
    facturas.append(factura1)

    factura2 = [2,'Teclado',8,9,0.0]
    facturas.append(factura2)

    factura3 = [3,'Microfono',11,12,0.0]
    facturas.append(factura3)

    print(factura1)

    print(facturas)
   
    # Calcular Total

    for facturax in facturas:
        facturax[4] = facturax[2] * facturax[3]

    print(facturas)

    indice = 1

    for facturax in facturas:
        sheet1[f'A{indice}'] = facturax[0]
        sheet1[f'B{indice}'] = facturax[1]
        sheet1[f'C{indice}'] = facturax[2]
        sheet1[f'D{indice}'] = facturax[3]

        indice += 1 # indice = indice + 1

    wb1.save(r'C:\Users\dguai\OneDrive\Documents\GitHub\python_09-01_2025\02_python\03_david\02_intermedio\archivos\Productos.xlsx')