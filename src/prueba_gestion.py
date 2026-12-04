from pathlib import Path
from gestion_datos import (
    cargar_dispositivos,
    buscar_dispositivo,
    validar_dispositivo
)

ruta = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "dispositivos.json"
)

# Cargar dispositivos kari
dispositivos = cargar_dispositivos(ruta)

print("Dispositivos cargados:")
print(dispositivos)

# Buscar dispositivo por el id 
resultado = buscar_dispositivo(dispositivos, 1)

print("\nDispositivo encontrado:")
print(resultado)

#confirmar el dispositivo.
if resultado:
    if validar_dispositivo(resultado):
        print("\nEl dispositivo es válido.")
    else:
        print("\nEl dispositivo NO es válido.")