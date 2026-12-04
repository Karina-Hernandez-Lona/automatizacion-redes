import json
from pathlib import Path


def cargar_dispositivos(ruta):
    """Lee y devuelve la informacion de un archivo JSON."""
    ruta = Path(ruta)

    with ruta.open("r", encoding="utf-8") as archivo:
        return json.load(archivo)


def buscar_dispositivo(dispositivos, identificador):
    """Busca y devuelve un dispositivo por su identificador."""
    if not isinstance(dispositivos, list):
        return None

    for dispositivo in dispositivos:
        if isinstance(dispositivo, dict) and dispositivo.get("id") == identificador:
            return dispositivo

    return None


def validar_dispositivo(dispositivo):
    """Comprueba que los campos obligatorios sean texto valido."""
    if not isinstance(dispositivo, dict):
        return False

    campos = ["nombre", "tipo", "ip", "estado"]

    for campo in campos:
        valor = dispositivo.get(campo)
        if not isinstance(valor, str) or not valor.strip():
            return False

    return True
