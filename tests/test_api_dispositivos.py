import json
import tempfile
import unittest

from pathlib import Path

from src.api.app import app, RUTA_DATOS


class TestApiDispositivos(unittest.TestCase):

    def setUp(self):
        self.carpeta_temporal = tempfile.TemporaryDirectory()
        self.ruta_original = RUTA_DATOS

        import src.api.app as modulo_app
        modulo_app.RUTA_DATOS = Path(self.carpeta_temporal.name) / "dispositivos.json"

        dispositivo = {
            "id": 1,
            "nombre": "R1",
            "tipo": "Router Cisco IOS",
            "ip": "10.10.12.1",
            "estado": "Activo"
        }

        with modulo_app.RUTA_DATOS.open("w", encoding="utf-8") as archivo:
            json.dump([dispositivo], archivo, ensure_ascii=False, indent=4)

        app.config.update(TESTING=True)
        self.cliente = app.test_client()

    def tearDown(self):
        import src.api.app as modulo_app
        modulo_app.RUTA_DATOS = self.ruta_original
        self.carpeta_temporal.cleanup()

    def test_inicio(self):
        respuesta = self.cliente.get("/")
        self.assertEqual(respuesta.status_code, 200)

    def test_consultar_todos(self):
        respuesta = self.cliente.get("/api/dispositivos")
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(len(respuesta.get_json()), 1)

    def test_consultar_existente_e_inexistente(self):
        existente = self.cliente.get("/api/dispositivos/1")
        inexistente = self.cliente.get("/api/dispositivos/99")
        self.assertEqual(existente.status_code, 200)
        self.assertEqual(inexistente.status_code, 404)

    def test_crear_actualizar_y_eliminar(self):
        nuevo = {
            "nombre": "R3",
            "tipo": "Router Cisco IOS",
            "ip": "10.10.13.1",
            "estado": "Activo"
        }

        creado = self.cliente.post("/api/dispositivos", json=nuevo)
        self.assertEqual(creado.status_code, 201)

        actualizado = self.cliente.put(
            "/api/dispositivos/2",
            json={**nuevo, "estado": "Inactivo"}
        )
        self.assertEqual(actualizado.status_code, 200)

        eliminado = self.cliente.delete("/api/dispositivos/2")
        self.assertEqual(eliminado.status_code, 200)

    def test_rechazar_json_incompleto(self):
        respuesta = self.cliente.post(
            "/api/dispositivos",
            json={"nombre": "R3", "tipo": "Router"}
        )
        self.assertEqual(respuesta.status_code, 400)


if __name__ == "__main__":
    unittest.main()
