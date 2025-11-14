import pandas as pd
import numpy as np

# FUNCIÓN PARA LECTURA DEL ARCHIVO
def archivos(nombre_archivo):
    
    #Si al abrir el csv diera error porque no coinciden los números de columna:
    # on_bad_lines='skip' en la carga del df
    
    df1 = pd.read_csv(nombre_archivo, on_bad_lines='skip', index_col=0)
    pd.set_option('display.max_columns', None)

    return df1

# FUNCIÓN PARA EL EDA
def exploracion(df):
        print(f"La forma:")
        print(f"Tiene: {df.shape[0]} filas\nTiene: {df.shape[1]} columnas")
        print(f"\n-----------------------------\n")
        print(f"Las columnas son:")
        print(f"{df.columns}\n")
        print(f"\n-----------------------------\n")
        print(f"Los tipos de datos:")
        print(f"{df.dtypes}\n")
        print(f"\n-----------------------------\n")
        print(f"Los nulos:")
        print(f"{df.isnull().sum()}\n")
        print(f"\n-----------------------------\n")
        print(f"Los duplicados:")
        print(f"{df.duplicated().sum()}\n")
        print(f"\n-----------------------------\n")
        print(f"Los principales estadísticos:")
        print(f"{df.describe().T}\n")
        print(f"\n-----------------------------\n")
        print(f"Las modas de las columnas categóricas:\n")
        columnas_cat = df.select_dtypes(include = 'object')
        for columna in columnas_cat:
            if df[columna].isnull().any():
                print(f"Revisando {columna}")
                print(df[columna].value_counts())  
                print("") 
        print(f"\n-----------------------------\n")
        return