import pandas as pd
# print("Hola grupo como estan?, como van con el proyecto de violencia intrafamiliar?")

path = 'Archivocsv/V_intrafamiliar.csv'
df = pd.read_csv(path)
print(df.columns)
df = df.drop(columns=['Transgénero'])
df = df.drop(columns=['Grupo de edad quinquenal'])
df = df.drop(columns=['Pueblo Indígena'])
print("Fin eliminacion" );print("-" * 30)
#agrupar
df['Días de Incapacidad Medicolegal'] = df['Días de Incapacidad Medicolegal'].replace('Cero días y Sin información', 'Cero')
df['Días de Incapacidad Medicolegal'] = df['Días de Incapacidad Medicolegal'].replace('Sin días de incapacidad', 'Cero')
df['Días de Incapacidad Medicolegal'] = df['Días de Incapacidad Medicolegal'].replace('Cero días', 'Cero')
df['Días de Incapacidad Medicolegal'] = df['Días de Incapacidad Medicolegal'].replace('Cero días y sin información', 'Cero')
print("Fin agrupar" );print("-" * 30)

# Quitar tildes

df['Sexo del Agresor'] = df['Sexo del Agresor'].replace('TransgÃ©nero', 'Transgenero')
df['Sexo del Agresor'] = df['Sexo del Agresor'].replace('Transgénero', 'Transgenero')
df['Sexo del Agresor'] = df['Sexo del Agresor'].replace('Sin información', 'Sin información')
print("Sexo del agresor (unico)" )
print(df['Sexo del Agresor'].unique()); print("-" * 30)


#Resultado
df.to_csv('Archivocsv/V_intrafamiliar_paso1.csv', index=False)

print(df.head())

"""
1 a 30	182400
Cero días y Sin información	18561
Cero días	11202
Sin información	10078
Sin días de incapacidad	4983
31 a 90	4792
Cero días y sin información	4665
Más de 90
Cero
"""