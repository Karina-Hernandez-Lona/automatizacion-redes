# Practica 7-8: Gestion de datos, API REST y pruebas unitarias

## 1. Objetivo

Organizar la informacion de los dispositivos de red mediante JSON, implementar funciones de lectura y consulta en Python, verificar su comportamiento con pruebas unitarias y diseñar los endpoints REST del proyecto integrador.

## 2. Datos utilizados

Se utilizaron cinco routers registrados en `data/dispositivos.json`. Los campos son: identificador, nombre, tipo, direccion IP, estado, puerto Telnet y funcion.

| ID | Nombre | Tipo | IP | Estado | Puerto Telnet |
|---:|---|---|---|---|---:|
| 1 | R1 | Router Cisco IOS | 10.10.12.1 | Activo | 5001 |
| 2 | R2 | Router Cisco IOS | 10.10.12.2 | Activo | 5002 |
| 3 | R-LAN | Router Cisco IOS | 192.168.10.1 | Activo | 5003 |
| 4 | R-CORE-1 | Router Cisco IOS | 192.168.1.1 | Activo | 5004 |
| 5 | R-CORE-2 | Router Cisco IOS | 192.168.2.1 | Activo | 5004 |

## 3. Formatos JSON, YAML y XML

- **JSON:** utiliza objetos y arreglos; es compacto y se integra directamente con JavaScript y API REST.
- **YAML:** utiliza sangrias y pares clave-valor; es muy legible, pero depende de una correcta indentacion.
- **XML:** utiliza etiquetas de apertura y cierre; es extensible y estructurado, aunque resulta mas verboso.

Las representaciones del dispositivo R1 se encuentran en `formatos-datos/`. Para este proyecto se selecciono JSON por su facilidad de lectura, su soporte nativo en Python y su uso habitual en API REST.

## 4. Funciones de gestion

### `cargar_dispositivos(ruta)`
Recibe la ruta de un archivo JSON, abre el archivo con codificacion UTF-8 y devuelve su contenido como una estructura de Python.

### `buscar_dispositivo(dispositivos, identificador)`
Recibe una lista de dispositivos y un identificador. Recorre la lista y devuelve el dispositivo encontrado o `None` si no existe.

### `validar_dispositivo(dispositivo)`
Recibe un diccionario y verifica que `nombre`, `tipo`, `ip` y `estado` existan, sean cadenas de texto y no estén vacios.

## 5. Pruebas unitarias

Las pruebas se implementaron con `unittest`. Comprueban carga de JSON, busqueda existente e inexistente y validacion de datos correctos e incompletos. Tambien incluyen nombre vacio, direccion IP vacia y campo con tipo incorrecto.

Ejecutar desde la raiz del repositorio:

```powershell
python -m unittest discover -s tests -v
```

## 6. Conceptos de API REST

- **API:** conjunto de reglas que permite que aplicaciones intercambien funciones y datos.
- **REST:** estilo arquitectonico basado en recursos y operaciones HTTP.
- **Recurso:** entidad administrada por la API, como un dispositivo.
- **Endpoint:** URL disponible para realizar una operacion sobre un recurso.
- **HTTP:** protocolo de intercambio de solicitudes y respuestas.
- **Solicitud:** peticion que realiza el cliente al servidor.
- **Respuesta:** informacion devolvida por el servidor.
- **GET:** consulta recursos.
- **POST:** crea recursos.
- **PUT:** actualiza recursos.
- **DELETE:** elimina recursos.
- **Codigos HTTP:** indican el resultado, por ejemplo 200, 201, 400, 404 y 204.

| Metodo HTTP | Operacion | Aplicacion |
|---|---|---|
| GET | Consultar | Obtener todos los dispositivos |
| GET | Consultar | Obtener un dispositivo por ID |
| POST | Crear | Registrar un dispositivo |
| PUT | Actualizar | Modificar un dispositivo |
| DELETE | Eliminar | Eliminar un dispositivo |

## 7. Endpoints propuestos

| Metodo | Endpoint | Informacion recibida | Operacion | Respuesta esperada | Codigo |
|---|---|---|---|---|---|
| GET | `/api/dispositivos` | Ninguna | Consultar todos los dispositivos | Lista de dispositivos | 200 |
| GET | `/api/dispositivos/1` | ID en la URL | Consultar R1 | Datos del dispositivo | 200 o 404 |
| POST | `/api/dispositivos` | Objeto JSON del dispositivo | Crear un dispositivo | Dispositivo registrado | 201 o 400 |
| PUT | `/api/dispositivos/1` | ID y datos JSON | Actualizar R1 | Dispositivo actualizado | 200, 400 o 404 |
| DELETE | `/api/dispositivos/1` | ID en la URL | Eliminar R1 | Confirmacion sin cuerpo | 204 o 404 |

## 8. Evidencias

Las evidencias de esta practica deben incluir una captura de la ejecucion correcta del comando de pruebas y una captura de la estructura del repositorio o archivos JSON, YAML y XML.

## 9. Conclusiones

Organizar los datos de manera estructurada permite consultarlos, validarlos y compartirlos de forma consistente. JSON resulta adecuado por su legibilidad y compatibilidad con las API REST.

Una API permite la comunicacion entre aplicaciones, mientras que una API REST aplica una arquitectura basada en recursos, URLs y metodos HTTP. Las pruebas unitarias permiten comprobar funciones pequeñas de forma independiente y detectar errores antes de integrar el codigo en una aplicacion completa. Durante el desarrollo pueden aparecer errores por rutas incorrectas, campos incompletos, tipos de datos equivocados o datos inexistentes; las pruebas ayudan a localizar y corregir estas situaciones.
