import pandas as pd 
import matplotlib.pyplot as plt

ventas = None

def cargarDatos():
    global ventas

    ventas = pd.read_csv(r'C:\Users\dguai\OneDrive\Documents\GitHub\python_09-01_2025\02_python\03_david\04_ciencia_datos\03_pandas\data\use_sales_data.csv')

    print(type(ventas))
    print(ventas.columns)

    #print(ventas.info())

def getInfoGeneral():
    global ventas

    print(ventas.shape)

    print(ventas.head(5))
    print(ventas.tail(5))

def getEstadisticaoGeneral():
    global ventas

    mean = ventas['Unit_Cost'].mean()
    median = ventas['Unit_Cost'].median()

    print(f'Mediana = {median} , Media = {mean}')

def getGraficoGeneral():
    global ventas
    
    print(ventas['Customer_Age'].head(5))

    ventas['Customer_Age'].plot(kind='kde')
    plt.show()

def getGraficoResumen():
    global ventas

    resumen_edad1 = ventas['Age_Group'].value_counts()

    #print(type(resumen_edad1))
    print(resumen_edad1)

    resumen_edad1.plot(kind='pie')

    plt.show()

def selectColumnas():
    global ventas

    columnas1 = ventas[['Country','Revenue']]

    print(type(columnas1))

    print(columnas1.head(5))

def addColumnas():
    global ventas

    ventas['Revenue2']= ventas['Revenue'] * 10
           
    columnas1 = ventas[['Country','Revenue','Revenue2']]

    print(type(columnas1))

    print(columnas1.head(5))


def selectFilasFiltros1():
    global ventas

    filtro1 = ventas['Country'] == 'Canada'

    ventas_canada = ventas.loc[filtro1]

    #print(ventas_canada['Country'].head(50))

    print(ventas_canada.head(50))

    ventas_canada_estados = ventas_canada['State'].value_counts()

    ventas_canada_estados.plot(kind='bar')

    plt.show()

def getIA():
    global ventas

    # SELECT Country,Unit_Cost, Unit_Price where Unit_Cost > 500

    result = ventas.loc[ventas['Unit_Cost'] > 500, ['Country', 'Unit_Cost', 'Unit_Price']]

    print(result)

def selectFilasFiltros2():
    global ventas

    query1 = 'Country == "United States" and State=="California"'

    ventas_canada = ventas.query(query1)

    print(type(ventas_canada))

    print(ventas_canada)

def selectAreas():
    global ventas

    # Celda
    celda1 = ventas.iloc[0,0]
    print(type(celda1))

    print(celda1)


    # Area
    area1 = ventas.iloc[1000:1050,2:4]
    print(type(area1))
    
    print(area1)

def selectGrupos1():
    global ventas

    grupo1 = ventas.groupby('Country')['Profit'].sum()
    print(type(grupo1))
    
    print(grupo1)

    grupo2 = ventas.groupby(['Country','Customer_Gender'])['Profit'].sum()
    print(type(grupo2))
    
    print(grupo2)

    grupo3 = ventas.groupby(['Country','Customer_Gender'])[['Profit','Revenue']].sum()
    print(type(grupo3))
    
    print(grupo3)

    grupo4 = ventas.groupby(['Country','Customer_Gender'])[['Profit','Revenue']].agg(['sum','max','min'])
    print(type(grupo4))
    
    print(grupo4)

def selectTablasDinamicas1():
    global ventas

    tabla1 = ventas.pivot_table(values='Profit',
                                index='Country',
                                aggfunc='sum')
    
    print(type(tabla1))
    print(tabla1)

    tabla2 = ventas.pivot_table(values=['Profit','Revenue'],
                                index=['Country','Customer_Gender'],
                                aggfunc=['sum','max','min'])
    
    print(type(tabla2))
    print(tabla2)


    tabla3 = ventas.pivot_table(values=['Profit'],
                                index=['Country'],
                                columns=['Product_Category'],
                                aggfunc=['sum'])
    
    print(type(tabla3))
    print(tabla3)

    tabla4 = ventas.pivot_table(values=['Profit','Revenue'],
                                index=['Country','Customer_Gender'],
                                columns=['Product_Category'],
                                aggfunc=['sum','max'])
    
    print(type(tabla4))
    print(tabla4)

def selectFilasRecorrer1():
    global ventas

    query1 = 'Country == "United States" and State=="California"'

    ventas_canada = ventas.query(query1)

    for index, row in ventas.iterrows():
        print(f'{index}.- {row["Country"]} {row["Profit"]}')

    ventas_canada.to_csv()

def exportar1():
    global ventas

    query1 = 'Country == "United States" and State=="California"'

    ventas_usa_california = ventas.query(query1)

    path1 = r'C:\Users\dguai\OneDrive\Documents\GitHub\python_09-01_2025\02_python\03_david\04_ciencia_datos\03_pandas\archivos\california.csv'
    
    ventas_usa_california.to_csv(path1)


if __name__ == "__main__":

    cargarDatos()

    #getInfoGeneral()

    #getEstadisticaoGeneral()

    #getGraficoGeneral()

    #getGraficoResumen()

    #selectColumnas()

    #addColumnas()

    #selectFilasFiltros1()

    #getIA()

    #selectFilasFiltros2()

    #selectAreas()

    #selectGrupos1()

    #selectTablasDinamicas1()

    #selectFilasRecorrer1()

    exportar1()