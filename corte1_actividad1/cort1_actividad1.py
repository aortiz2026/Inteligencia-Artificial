import pandas as pd

datos = {

    'marca':['audi','bmw','kia'],
    'cantidad':[20,10,6],
    'costo_und':[100000000,80000000,50000000]

}

df = pd.DataFrame(datos)
print(df)

df['total'] = df['cantidad'] * df['costo_und']

print(df)

marca_mayor = df[df['total'] >= df['total'].max()]

print(marca_mayor)