import pickle
from pathlib import Path
import pandas as pd

with open(Path(__file__).parent / "modelo" / "modelo_transporte.pkl", "rb") as archivo:
    escalador, modelo, nombres = pickle.load(archivo)

#prueba con datos nuevos
dato = pd.DataFrame({"pasajeros": [70], "tiempo_espera": [100]})

grupo = modelo.predict(escalador.transform(dato))[0]
print("Demanda:", nombres[grupo])
