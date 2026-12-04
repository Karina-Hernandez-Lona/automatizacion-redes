# Práctica 08 - Desarrollo de una API REST con Flask

## 1. Objetivo de la API

Desarrollar una API REST utilizando Flask para administrar dispositivos de red mediante operaciones CRUD (Crear, Consultar, Actualizar y Eliminar), almacenando la información en un archivo JSON.

## 2. Tecnologías utilizadas

- Python 3
- Flask
- JSON
- Visual Studio Code
- PowerShell

## 3. Estructura de archivos

automatizacion-redes/
│
├── src/
│   ├── api/
│   │   └── app.py
│   └── gestion_datos.py
│
├── data/
│   └── dispositivos.json
│
├── tests/
│   └── test_gestion_datos.py
│
├── docs/
│   └── practica-08/
│       └── README.md
│
└── requirements.txt


## 4. Instrucciones para instalar dependencias

Activar el entorno virtual:

```bash
.venv\Scripts\activate
```

Instalar Flask:

```bash
pip install Flask
```

Actualizar dependencias:

```bash
pip freeze > requirements.txt
```

## 5. Instrucciones para ejecutar Flask

Desde la raíz del proyecto ejecutar:

```bash
python src/api/app.py
```

La aplicación estará disponible en:

```text
http://127.0.0.1:5000
```

## 6. Descripción de cada endpoint

| Método | Endpoint | Descripción |
|----------|----------|----------|
| GET | / | Verifica el funcionamiento de la API |
| GET | /api/dispositivos | Consulta todos los dispositivos |
| GET | /api/dispositivos/<id> | Consulta un dispositivo por ID |
| POST | /api/dispositivos | Registra un nuevo dispositivo |
| PUT | /api/dispositivos/<id> | Actualiza un dispositivo existente |
| DELETE | /api/dispositivos/<id> | Elimina un dispositivo existente |

## 7. Explicación de las operaciones CRUD

### Create (POST)
Permite registrar un nuevo dispositivo en el archivo JSON.

### Read (GET)
Permite consultar todos los dispositivos o un dispositivo específico mediante su ID.

### Update (PUT)
Permite modificar la información de un dispositivo existente.

### Delete (DELETE)
Permite eliminar un dispositivo del archivo JSON.

## 8. Ejemplos de solicitudes y respuestas

### GET /api/dispositivos

Respuesta:

```json
[
  {
    "id": 1,
    "nombre": "R1",
    "tipo": "Router Cisco IOS"
  }
]
```

### POST /api/dispositivos

Solicitud:

```json
{
  "nombre": "Router-R3",
  "tipo": "Router",
  "ip": "192.168.1.5",
  "estado": "Activo"
}
```

Respuesta:

```json
{
  "mensaje": "Dispositivo registrado correctamente"
}
```

### PUT /api/dispositivos/6

Solicitud:

```json
{
  "nombre": "Router-R3",
  "tipo": "Router",
  "ip": "192.168.1.5",
  "estado": "Inactivo"
}
```

Respuesta:

```json
{
  "mensaje": "Dispositivo actualizado correctamente"
}
```

### DELETE /api/dispositivos/6

Respuesta:

```json
{
  "mensaje": "Dispositivo eliminado correctamente"
}
```

## 9. Evidencias de ejecución

- Ejecución correcta de Flask en el puerto 5000.
- Consulta de todos los dispositivos mediante GET.
- Consulta de dispositivos por ID.
- Registro de nuevos dispositivos mediante POST.
- Actualización de dispositivos mediante PUT.
- Eliminación de dispositivos mediante DELETE.
- Verificación de los cambios directamente en el archivo `dispositivos.json`.
- Ejecución satisfactoria de las pruebas unitarias.

## 10. Conclusiones del equipo

Durante la práctica se desarrolló una API REST con Flask para administrar dispositivos de red mediante operaciones CRUD. Se comprobó el funcionamiento de cada endpoint y la persistencia de los datos en un archivo JSON. Además, se verificó que las funciones desarrolladas en prácticas anteriores continúan operando correctamente mediante pruebas unitarias, fortaleciendo el proceso de desarrollo y validación de aplicaciones basadas en servicios web.
