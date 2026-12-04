import json
import sys
from pathlib import Path

from flask import Flask, jsonify, request


RAIZ_REPOSITORIO = Path(__file__).resolve().parents[2]
if str(RAIZ_REPOSITORIO) not in sys.path:
    sys.path.insert(0, str(RAIZ_REPOSITORIO))

from src.gestion_datos import validar_dispositivo


app = Flask(__name__)
RUTA_DATOS = RAIZ_REPOSITORIO / "data" / "dispositivos.json"


def cargar_dispositivos():
    """Lee los dispositivos almacenados en JSON."""
    with RUTA_DATOS.open("r", encoding="utf-8") as archivo:
        return json.load(archivo)


def guardar_dispositivos(dispositivos):
    """Guarda los cambios en el archivo JSON."""
    with RUTA_DATOS.open("w", encoding="utf-8") as archivo:
        json.dump(dispositivos, archivo, indent=4, ensure_ascii=False)


@app.route("/", methods=["GET"])
def inicio():
    return jsonify({
        "mensaje": "API de automatizacion de redes",
        "estado": "Funcionando"
    }), 200


@app.route("/api/dispositivos", methods=["GET"])
def obtener_dispositivos():
    return jsonify(cargar_dispositivos()), 200


@app.route("/api/dispositivos", methods=["POST"])
def agregar_dispositivo():
    nuevo = request.get_json(silent=True)

    if not isinstance(nuevo, dict):
        return jsonify({
            "error": "Se requiere un objeto JSON valido"
        }), 400

    if not validar_dispositivo(nuevo):
        return jsonify({
            "error": "Se requieren nombre, tipo, ip y estado como cadenas no vacias"
        }), 400

    dispositivos = cargar_dispositivos()
    nuevo["id"] = max(
        [dispositivo["id"] for dispositivo in dispositivos],
        default=0
    ) + 1
    dispositivos.append(nuevo)
    guardar_dispositivos(dispositivos)

    return jsonify({
        "mensaje": "Dispositivo registrado correctamente",
        "dispositivo": nuevo
    }), 201


@app.route("/api/dispositivos/<int:id>", methods=["GET"])
def obtener_dispositivo(id):
    dispositivos = cargar_dispositivos()

    for dispositivo in dispositivos:
        if dispositivo["id"] == id:
            return jsonify(dispositivo), 200

    return jsonify({
        "error": "Dispositivo no encontrado"
    }), 404


@app.route("/api/dispositivos/<int:id>", methods=["PUT"])
def actualizar_dispositivo(id):
    datos = request.get_json(silent=True)

    if not isinstance(datos, dict):
        return jsonify({
            "error": "Se requiere un objeto JSON valido"
        }), 400

    if not validar_dispositivo(datos):
        return jsonify({
            "error": "Se requieren nombre, tipo, ip y estado como cadenas no vacias"
        }), 400

    dispositivos = cargar_dispositivos()

    for dispositivo in dispositivos:
        if dispositivo["id"] == id:
            dispositivo["nombre"] = datos["nombre"]
            dispositivo["tipo"] = datos["tipo"]
            dispositivo["ip"] = datos["ip"]
            dispositivo["estado"] = datos["estado"]

            guardar_dispositivos(dispositivos)

            return jsonify({
                "mensaje": "Dispositivo actualizado correctamente",
                "dispositivo": dispositivo
            }), 200

    return jsonify({
        "error": "Dispositivo no encontrado"
    }), 404


@app.route("/api/dispositivos/<int:id>", methods=["DELETE"])
def eliminar_dispositivo(id):
    dispositivos = cargar_dispositivos()

    for dispositivo in dispositivos:
        if dispositivo["id"] == id:
            dispositivos.remove(dispositivo)
            guardar_dispositivos(dispositivos)

            return jsonify({
                "mensaje": "Dispositivo eliminado correctamente"
            }), 200

    return jsonify({
        "error": "Dispositivo no encontrado"
    }), 404


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
