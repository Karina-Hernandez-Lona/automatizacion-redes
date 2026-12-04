import json
from pathlib import Path


def cargar_dispositivos(ruta):
  
    Carga los dispositivos desde un archivo JSON.
    
    ruta = Path(ruta)

    with ruta.open("r", encoding="utf-8") as archivo:
        return json.load(archivo)


def buscar_dispositivo(dispositivos, identificador):
    """
    Busca un dispositivo por su ID.
    """
    for dispositivo in dispositivos:
        if dispositivo["id"] == identificador:
            return dispositivo

    return None


def validar_dispositivo(dispositivo):
    """
    Valida que un dispositivo tenga los campos obligatorios.
    """
    campos_obligatorios = [
        "nombre",
        "tipo",
   