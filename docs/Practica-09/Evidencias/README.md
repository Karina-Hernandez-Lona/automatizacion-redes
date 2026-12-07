# Sistema de Automatización de Infraestructura Digital

## Descripción General

El Sistema de Automatización de Infraestructura Digital es un proyecto integrador desarrollado en la asignatura **Automatización de Infraestructura Digital I**. El proyecto integra simulación de redes, automatización mediante Python, almacenamiento de información en formato JSON, pruebas unitarias y una API REST desarrollada con Flask para la administración de dispositivos de red.

---

# Problema que busca resolver

La administración manual de dispositivos de red suele ser lenta, repetitiva y propensa a errores humanos. Además, la información de los dispositivos puede encontrarse dispersa y resultar difícil de administrar.

Este sistema busca resolver estos problemas mediante la automatización de tareas de configuración y consulta de dispositivos, así como la centralización de la información de la infraestructura a través de una API REST.

---

# Objetivo General

Diseñar e implementar un sistema de automatización de infraestructura digital que permita administrar dispositivos de red mediante Python, archivos JSON y una API REST desarrollada con Flask, utilizando una infraestructura simulada en GNS3 para validar su funcionamiento.

---

# Arquitectura y Componentes

## Infraestructura de Red

- Routers Cisco IOSv
- Switch multicapa
- Switch Ethernet
- Hosts VPCS
- Network Automation Container (NAC)
- Simulación desarrollada en GNS3

## Componentes de Software

### Python
Utilizado para la automatización de tareas y desarrollo de scripts.

### JSON
Utilizado para almacenar información estructurada de los dispositivos.

### Flask
Framework utilizado para desarrollar la API REST.

### Postman
Herramienta utilizada para probar los endpoints de la API.

### Git y GitHub
Utilizados para el control de versiones y gestión del proyecto.

---

# Herramientas Utilizadas

| Herramienta | Función |
|------------|----------|
| Python | Automatización y programación |
| GNS3 | Simulación de redes |
| Docker | Contenedores |
| VMware Workstation | Virtualización |
| Visual Studio Code | Desarrollo de código |
| Git | Control de versiones |
| GitHub | Gestión del proyecto |
| Flask | Desarrollo de API REST |
| Postman | Pruebas de API |
| JSON | Almacenamiento de datos |

---

# Instrucciones de Instalación y Ejecución

## 1. Clonar el repositorio

```bash
git clone https://github.com/usuario/proyecto.git
cd proyecto
```

## 2. Crear entorno virtual

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Linux

```bash
source venv/bin/activate
```

## 3. Instalar dependencias

```bash
pip install flask
```

## 4. Ejecutar la API

```bash
python app.py
```

## 5. Acceder al servidor

```text
http://localhost:5000
```

## 6. Ejecutar los scripts de automatización

```bash
python topologia_1_routers.py
python topologia_2_lan.py
python topologia_3_dos_redes.py
```

---

# Descripción de los Scripts

## dispositivos.py

Representa los dispositivos de red utilizando variables, listas, diccionarios, ciclos y funciones.

## topologia_1_routers.py

Automatiza la configuración y consulta de dos routers conectados punto a punto.

## topologia_2_lan.py

Automatiza la configuración de una red LAN conformada por un router, un switch y una PC.

## topologia_3_dos_redes.py

Configura dos redes LAN conectadas mediante un router y consulta interfaces y tabla de rutas.

## test_dispositivos.py

Implementa pruebas unitarias para validar las funciones encargadas de administrar dispositivos.

## app.py

Servidor principal Flask encargado de exponer la API REST.

---

# Endpoints de la API

## Obtener todos los dispositivos

```http
GET /dispositivos
```

## Obtener un dispositivo por ID

```http
GET /dispositivos/<id>
```

## Crear un nuevo dispositivo

```http
POST /dispositivos
```

## Actualizar un dispositivo

```http
PUT /dispositivos/<id>
```

## Eliminar un dispositivo

```http
DELETE /dispositivos/<id>
```

---

# Pruebas Realizadas

## Pruebas de Conectividad

- Comunicación entre routers.
- Verificación de interfaces.
- Comprobación de redes LAN.
- Validación de tablas de enrutamiento.

## Pruebas de Automatización

- Conexión mediante Telnet.
- Ejecución automática de comandos.
- Configuración remota de dispositivos.

## Pruebas Unitarias

- Validación de funciones.
- Verificación de resultados esperados.
- Detección de errores lógicos.

## Pruebas de API

Utilizando Postman se verificó:

- Método GET
- Método POST
- Método PUT
- Método DELETE
- Respuestas HTTP
- Manejo de errores

---

# Resultados Obtenidos

Se logró implementar una solución funcional capaz de:

- Simular una infraestructura de red.
- Automatizar configuraciones mediante Python.
- Almacenar información estructurada de dispositivos.
- Validar código mediante pruebas unitarias.
- Administrar dispositivos mediante una API REST.
- Ejecutar operaciones CRUD completas.
- Realizar pruebas de funcionamiento utilizando Postman.

---

# Conclusiones

El proyecto permitió aplicar de manera práctica los conocimientos adquiridos durante la asignatura de Automatización de Infraestructura Digital I. A través de las diferentes prácticas se desarrollaron competencias en simulación de redes, programación con Python, automatización de infraestructura, pruebas de software y desarrollo de servicios REST.

El sistema desarrollado demuestra cómo la automatización puede optimizar la administración de redes al reducir tareas repetitivas, minimizar errores humanos y centralizar la gestión de dispositivos. Asimismo, fortaleció habilidades de investigación, documentación técnica, resolución de problemas y trabajo colaborativo.

Como trabajo futuro, el sistema puede evolucionar incorporando bases de datos relacionales, autenticación de usuarios, protocolos seguros como SSH, monitoreo en tiempo real e integración con herramientas profesionales de automatización como Netmiko, NAPALM o Ansible para acercarlo a entornos reales de producción.
