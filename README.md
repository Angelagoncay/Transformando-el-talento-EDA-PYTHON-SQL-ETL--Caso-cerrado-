# Proyecto 3: Transformando el talento - GRUPO 3 - CASO CERRADO
Por Rocío Rapirez, Elena Jiménez, Irina Ostojic y ÁngelaGonCay

# Descripción del proyecto🎬 
Este proyecto ha sido desarrollado en equipo como práctica dentro del Bootcamp de Data Analytics de Adalab.

Consiste en el análisis de un conjunto de datos de empleados de la empresa ABC Corporation, con el objetivo de identificar los factores que influyen en la satisfacción laboral y la rotación de personal.

El trabajo se centra en aplicar técnicas de análisis exploratorio (EDA), limpieza y transformación de datos, y visualización analítica mediante Python y sus librerías principales.

A partir de los resultados, se busca comprender las causas por las que algunos empleados abandonan la empresa y otros deciden permanecer, con el fin de proponer estrategias que mejoren la retención del talento y el bienestar laboral.

# Storytelling🎬
En una noche lluviosa de 1950, la agencia de detectives Caso Cerrado recibe una llamada urgente desde las oficinas de ABC Corporation. Un misterio recorre los pasillos de la empresa:

“Las ganas de quedarse han muerto… y nadie sabe por qué.”

Nuestra misión es resolver el caso. Para ello, analizaremos los datos, interrogaremos a las variables y encontraremos al verdadero culpable detrás de la rotación de empleados y la baja satisfacción laboral.

# Misión y objetivos 🎯
Descubra los factores clave que influyen en la decisión de los empleados de quedarse o marcharse de la empresa.
Retener el talento dentro de ABC Corporation.

# Líneas de investigación 🧭
¿Por qué algunos empleados deciden irse? ¿Con qué factores se relacionan?
¿Por qué otros se quedan? ¿Qué los motiva a permanecer en la organización?

# Herramientas y tecnologías utilizadas 🧰
Python: Pandas, NumPy, Matplotlib, Seaborn, SciPy
Jupyter Notebook
SQL / MySQL
GitHub

# Contenido del repositorio 📦
📁 FASE1-y-2_EDA-y-NULOS.ipynb → Exploración inicial, limpieza y gestión de nulos
📁 FASE3_VISUALIZACION-DATOS.ipynb → Visualización y análisis de resultados
📁 FASE4-y-5_ETL-y-SQL.ipynb → Carpeta con BONUS: ETL y conexión para traspasar información de Python a la BBDD de MySQL
ETL 1 (CON VISUALIZACIONES) → Donde hemos hecho un proceso de ETL que incluye visualizaciones
ETL_caso-cerrado.ipynb → Documento donde hemos ido realizando las pruebas
hr_raw_data.csv → CSV de los datos proporcionados por la empresa
hr_clean_data.csv → CSV de los datos ya limpios después de aplicar las funciones de ETL
lectura.py → Archivo python con función de lectura
limpieza.py → Archivo python con función de limpieza
visualizaciones.py → Archivo python con función para ver visualizaciones
main.py → Archivo python principal para ejecutar el resto de archivos
ETL 2 (CON SQL)
ETL_caso-cerrado.ipynb → Documento donde hemos ido realizando las pruebas
hr_raw_data.csv → CSV de los datos proporcionados por la empresa
etl_funciones.py → Archivo python con todas las funciones, incluyendo la creación de la BBDD en SQL. Nuestra tabla se llamará igual que la BBDD: "caso_cerrado_bbdd"
main.py → Archivo python principal para ejecutar las funciones
FASE-5_SQL → Documento donde también hemos realizado el proceso de creación e inserción de la BBDD en SQL. Aquí nuestra tabla se llamara "rrhh"
📑 documentacion.md → Documento donde se explica qué tipo de información se encuentra en cada columna
🗄️ hr_raw_data.csv → CSV de los datos proporcionados por la empresa
🗄️ hr_clean_data.csv → CSV de los datos ya limpios
📄 README.md → Este documento
🔍 Metodología aplicada
Exploración y análisis mediante EDA
Gestión de nulos y outliers
Aplicación de técnicas analíticas para detectar patrones ocultos.
Búsqueda de correlaciones y visualizaciones
Formulación de factores que explican la rotación.
Conclusiones y recomendaciones para retener el talento.

# Preguntas destacadas:❓
¿Qué diferencias hay en la satisfacción entre quienes se han ido y quienes siguen?
¿Qué perfil de estudios o puesto de trabajo tienen mayor satisfacción?
¿Cómo varía el número de empleados que se fueron o se quedaron según los años que llevaban en la empresa?
¿Viajar afecta la satisfacción o la rotación?
¿Qué variables están más correlacionadas con la satisfacción laboral?
¿Qué relación hay entre el salario y la antigüedad de los empleados que se quedaron, según si trabajan en remoto o no?

# Aprendizajes y reflexiones 📚
Los errores y la mala calidad de los datos (nulos, duplicados, formatos inconsistentes) se convirtieron en oportunidades para definir reglas claras de estandarización y validación de datos.
La visualización de conexiones entre columnas (como empleados, departamentos, managers, evaluaciones, abandonos...) permitió descubrir relaciones que no se ven de un simple vistazo
El trabajo destacó la importancia de documentar bien cada paso que se toma en la empresa para asegurar consistencia en los datos, reproducibilidad y trazabilidad a largo plazo.

# Próximos pasos 📝
Automatizar el pipeline en ETL: extraer, limpiar y versionar los datos en funciones
Implementar paneles interactivos (con Power BI o Tableau) para monitorear cambios: tasa de rotación, causas de salida
Integrar nuevas fuentes de datos relevantes: mejores encuestas de clima y pulso, cuestionario de salida...
Documentar y versionar todo el proyecto para facilitar el mantenimiento y transferencia a RR.HH.
Revisar y completar los datos: asegúrese de que los registros de los empleados estén completos y actualizados (evitar nulos en datos importantes como fecha de ingreso, departamento o satisfacción).
Actualizar periódicamente los datos: si se quieren análisis continuos, los datos deben cargarse de forma regular y con seguimiento de cambios.
Priorizar calidad sobre cantidad: es mejor trabajar con datos bien escritos y completos que con grandes cantidades de información sucia.

# Presentación 🎞️
https://www.canva.com/design/DAG0n5W6AYA/rAZtzRmvKAmXKUTSdWdfPw/edit?utm_content=DAG0n5W6AYA&utm_campaign=designshare&utm_medium=link2&utm_source=sharebutton


** Ángela González Cayero. Fecha de Entrega Septiembre-2025  angelagoncay@gmail.com
