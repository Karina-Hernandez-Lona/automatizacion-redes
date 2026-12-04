import json
import tempfile
import unittest

from pathlib import Path

from src.gestion_datos import (
    cargar_dispositivos,
    buscar_dispositivo,
    validar_dispositivo
)


class TestGestionDatos(unittest.TestCase):

    def setUp(self):
        """
        Datos de prueba utilizados en cada test.
        """
        self.dispositivos = [
            {
                "id": 1,
                "nombre": "R1",
                "tipo": "Router Cisco IOS",
                "ip": "10.10.12.1",
                "estado": "Activo"
            },
            {
                "id": 2,
                "nombre": "R2",
                "tipo": "Router Cisco IOS",
                "ip": "10.10.12.2",
                "estado": "Activo"
            }
        ]

    def test_buscar_dispositivo_existente(self):
        """
        Verifica que se encuentre un dispositivo existente.
        """
        resultado = buscar_dispositivo(
            self.dispositivos,
            1
        )

        self.assertEqual(
            resultado["nombre"],
            "R1"
        )

    def test_buscar_dispositivo_inexistente(self):
        """
        Verifica que se devuelva None cuando no existe el dispositivo.
        """
        resultado = buscar_dispositivo(
            self.dispositivos,
            99
        )

        self.assertIsNone(resultado)

    def test_validar_dispositivo_correcto(self):
        """
        Verifica que un dispositivo válido sea aceptado.
        """
        dispositivo = {
            "nombre": "R-LAN",
            "tipo": "Router Cisco IOS",
            "ip": "192.168.10.1",
            "estado": "Activo"
        }

        self.assertTrue(
            validar_dispositivo(dispositivo)
        )

    def test_validar_dispositivo_incompleto(self):
        """
        Verifica que un dispositivo incompleto sea rechazado.
        """
        dispositivo = {
            "nombre": "R-LAN",
            "tipo": "Router Cisco IOS",
            "ip": "192.168.10.1"
        }

        self.assertFalse(
            validar_dispositivo(dispositivo)
        )

    def test_cargar_dispositivos(self):
        """
        Verifica la carga correcta de un archivo JSON.
        """
        with tempfile.TemporaryDirectory() as carpeta:

            ruta = Path(carpeta) / "datos.json"

            with ruta.open(
                "w",
                encoding="utf-8"
            ) as archivo:

                json.dump(
                    self.dispositivos,
                    archivo,
                    ensure_ascii=False,
                    indent=4
                )

            resultado = cargar_dispositivos(ruta)

            self.assertEqual(
                len(resultado),
                2
            )

            self.assertEqual(
                resultado[0]["nombre"],
                "R1"
            )

    def test_validar_nombre_vacio(self):
        dispositivo = {
            "nombre": " ",
            "tipo": "Router Cisco IOS",
            "ip": "192.168.10.1",
            "estado": "Activo"
        }

        self.assertFalse(validar_dispositivo(dispositivo))

    def test_validar_ip_vacia(self):
        dispositivo = {
            "nombre": "R-LAN",
            "tipo": "Router Cisco IOS",
            "ip": "",
            "estado": "Activo"
        }

        self.assertFalse(validar_dispositivo(dispositivo))

    def test_validar_campo_con_tipo_incorrecto(self):
        dispositivo = {
            "nombre": "R-LAN",
            "tipo": "Router Cisco IOS",
            "ip": 192168101,
            "estado": "Activo"
        }

        self.assertFalse(validar_dispositivo(dispositivo))


if __name__ == "__main__":
    unittest.main()
