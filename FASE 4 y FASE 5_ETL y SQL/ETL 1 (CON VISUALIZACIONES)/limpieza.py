import pandas as pd
import numpy as np

def limpieza(df):
    nuevas_columnas = {}
    for col in df.columns:
        nuevas_columnas[col] = col.lower().replace(".", "")

    df.rename(columns = nuevas_columnas, inplace = True)

    return df

# OTRAS FUNCIONES A REVISAR
"""# Aplicar el método .str.title() a la columna especificada de un DataFrame.
def aplicar_title(df, columna):
    df[columna] = df[columna].str.title()
    return df

# Convierte la columna especificada de un DataFrame al tipo entero (int).
def convertir_a_int(df, columna):
    df[columna] = df[columna].astype(int)
    return df

# Limpia símbolos no numéricos, normaliza decimales y convierte la columna a tipo Int64.
def limpieza_conversion_int(df, columna):
    df[columna] = (
        df[columna]
        .astype(str)  # Asegura que todos los valores sean string
        .str.replace(r"[^0-9,\.]", "", regex=True)  # Elimina símbolos no numéricos
        .str.replace(",", ".", regex=False)         # Convierte comas en puntos
        .astype(float)                              # Convierte a float
        .astype("Int64"))                           # Convierte a entero tolerante a nulos
    return df

# Limpia símbolos no numéricos, normaliza decimales y convierte la columna a tipo float.
def limpieza_conversion_float(df, columna):
    df[columna] = (df[columna].astype(str).str.replace(r"[^0-9,\.]", "", regex=True).str.replace(",", ".", regex=False).astype(float))
    return df"""