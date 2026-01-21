import pandas as pd
import gdown
import os
from ydata_profiling import ProfileReport

# Configuración del archivo
id_archivo = '1yr0yFbt_yGUw1WxgFbzEetj-HIJGNI2v'
url_descarga = f'https://drive.google.com/uc?id={id_archivo}'
nombre_archivo = 'datos.csv'

# Verificación: Solo descarga si el archivo NO existe
if not os.path.exists(nombre_archivo):
    print(f"Descargando {nombre_archivo}...")
    gdown.download(url_descarga, nombre_archivo, quiet=False)
else:
    print(f"El archivo '{nombre_archivo}' ya existe. Saltando descarga.")



# Leer y procesar
df = pd.read_csv(nombre_archivo)
df = df.drop(columns=["Transgénero", "Orientación Sexual"], errors="ignore")

# Generar el reporte
profile = ProfileReport(df, title="Reporte Online")

# Guardar como HTML para ver en PyCharm
profile.to_file("reporte_violencia2.html")

print("Reporte generado con éxito. Búscalo en tu carpeta como 'reporte_violencia.html'")