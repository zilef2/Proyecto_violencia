import pandas as pd
# print("Hola grupo como estan?, como van con el proyecto de violencia intrafamiliar?")

path = 'Archivocsv/V_intrafamiliar.csv'
df = pd.read_csv(path)
print(df.head())

