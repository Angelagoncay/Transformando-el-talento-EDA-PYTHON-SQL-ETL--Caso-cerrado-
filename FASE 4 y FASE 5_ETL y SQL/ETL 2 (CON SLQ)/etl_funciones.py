import pandas as pd
import pymysql
from sqlalchemy import create_engine

# Configuración de la base de datos
host = '127.0.0.1'
user = 'root'
password = 'AlumnaAdalab'
database = 'caso_cerrado_bbdd'

# =====================
# EXTRACT: Obtener los datos desde los archivos CSV
# =====================
def extract_data(file_path):
    print(f"Extrayendo datos desde '{file_path}'")
    print("-"*80)
    df = pd.read_csv(file_path, on_bad_lines='skip', index_col=0)
    pd.set_option('display.max_columns', None)
    print("Mostrando la cabecera del documento:")
    print(df.head())
    print("="*100)
    return df

# =====================
# TRANSFORM: Limpiar y transformar los datos
# =====================
def transformacion_datos(df):
    print("Transformando datos...")
    print("-"*80)
    print("Capitalizando los títulos de las columnas")
    print("="*100)
    df.columns = df.columns.str.capitalize()
    return df.head()

# =====================
# LOAD: Crear la base de datos y cargar los datos
# =====================
def create_db():
    # Conectar a MySQL usando pymysql
    connection = pymysql.connect(
        host=host,
        user=user,
        password=password)

    # Crear un cursor
    cursor = connection.cursor()

    # Crear una base de datos si no existe
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {database}")
    print("Base de Datos creada exitosamente.")
    print("="*100)

    # Cerrar la conexión
    connection.close()

def load_data(table_name, df):
    print(f"Cargando datos en la tabla {table_name}...")
    print("-"*80)

    # Crear conexión a MySQL usando SQLAlchemy
    engine = create_engine(f'mysql+pymysql://{user}:{password}@{host}/{database}')

    # Insertar datos desde el DataFrame en MySQL
    df.to_sql(table_name, con=engine, if_exists='append', index=False)
    print(f"Datos insertados en la tabla {table_name} exitosamente.")

# =====================
# Proceso ETL completo
# =====================
def etl_process():
    # Crear la base de datos
    create_db()

    # Extraer, transformar y cargar datos
    datos = extract_data('hr_raw_data.csv')
    datos_transformados = transformacion_datos(datos)
    load_data('caso_cerrado_bbdd', datos_transformados)