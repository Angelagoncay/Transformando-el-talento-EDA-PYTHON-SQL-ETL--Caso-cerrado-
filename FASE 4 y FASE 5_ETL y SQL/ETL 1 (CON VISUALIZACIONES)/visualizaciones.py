#Visualizaciones
import matplotlib.pyplot as plt


def plot_histogramas_todas_variables(df, bins=30):
    """
    Genera histogramas para todas las variables numéricas en el DataFrame.

    Parámetros:
    - df: pandas.DataFrame con datos procesados.
    - bins: número de barras en cada histograma (por defecto 30).
    """
    # Seleccionar columnas numéricas
    columnas_num = df.select_dtypes(include=['number']).columns

    for columna in columnas_num:
        plt.figure(figsize=(8, 5))
        plt.hist(df[columna].dropna(), bins=bins, edgecolor='black')
        plt.title(f'Histograma de {columna}')
        plt.xlabel(columna)
        plt.ylabel('Frecuencia')
        plt.grid(True)
        plt.tight_layout()
        plt.show();