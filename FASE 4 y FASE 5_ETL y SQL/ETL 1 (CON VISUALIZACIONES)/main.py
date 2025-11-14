import lectura as lec
import limpieza as lim
import visualizaciones as vc


# Ejecutar el proceso ETL completo
df = lec.archivos("hr_raw_data.csv")
lec.exploracion(df)
df_limpio = lim.limpieza(df)
vc.plot_histogramas_todas_variables(df)
df_limpio.to_csv("hr_data_clean.csv", index=False)