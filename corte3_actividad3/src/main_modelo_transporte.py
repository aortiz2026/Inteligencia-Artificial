import pickle
from pathlib import Path
import pandas as pd

with open(Path(__file__).parent / "modelo" / "modelo_transporte.pkl", "rb") as archivo:
    modelo = pickle.load(archivo)

#prueba con datos nuevos
viaje = pd.DataFrame({"hora_pico_Si": [0], "llueve_Si": [1]})

print("Retraso:", "Si" if modelo.predict(viaje)[0] == 1 else "No")
print(f"Probabilidad de retraso: {modelo.predict_proba(viaje)[0][1]:.0%}")