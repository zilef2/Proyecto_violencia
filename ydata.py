import pandas as pd
import gdown
from ydata_profiling import ProfileReport

# ID extraído de tu URL: 1yr0yFbt_yGUw1WxgFbzEetj-HIJGNI2v
id_archivo = '1yr0yFbt_yGUw1WxgFbzEetj-HIJGNI2v'
url_descarga = f'https://drive.google.com/uc?id={id_archivo}'

# Esto descarga el archivo al almacenamiento temporal de Colab
gdown.download(url_descarga, 'datos.csv', quiet=False)

# Leer y procesar
df = pd.read_csv('datos.csv')
profile = ProfileReport(df, title="Reporte Online")
# profile.to_notebook_iframe()

profile.to_file("reporte_violencia.html")

print("Reporte generado con éxito.")