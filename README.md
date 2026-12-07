# automatizacion-redes
Proyecto de automatización de redes y documentación de prácticas

## Avance del proyecto integrador

### Práctica 1
Preparación de la estación de automatización de redes.  
**Estado:** Completada.

### Práctica 2
Construcción de la red simulada en GNS3.  
**Estado:** Completada.

### Infraestructura construida

- Topología básica PC-Switch-PC.
- Topología con dos routers y un switch multicapa.
- Direccionamiento IP.
- Conectividad entre dispositivos.
- Protocolo OSPF.
- Verificación de tablas de enrutamiento.

### Próximo paso

Desarrollo de scripts y herramientas para automatizar tareas sobre la infraestructura de red.

---

## Conclusión

Esta práctica permitió conocer de manera más completa el funcionamiento de GNS3 y la forma en que se pueden construir y configurar redes virtuales utilizando diferentes dispositivos.

En la primera topología se trabajó con una red básica formada por dos computadoras y un switch, configurando direcciones IP y realizando pruebas de conectividad. En la segunda topología se utilizaron dos routers y un switch multicapa, además de realizar la configuración del protocolo OSPF.

Mediante las pruebas de conectividad y los comandos de verificación fue posible comprobar el correcto funcionamiento de los dispositivos y observar la información de las interfaces, los vecinos OSPF y las tablas de enrutamiento.

La infraestructura desarrollada servirá como base para las siguientes prácticas, en las cuales se podrán utilizar scripts y herramientas para automatizar tareas de administración y configuración de redes.

---

## Estado de la práctica

**Práctica 02: Completada.**

---

# Práctica 7-8: Gestion de datos, API REST y pruebas unitarias

**Estado:** Completada.

Se agregó el archivo estructurado [data/dispositivos.json](data/dispositivos.json), las funciones de gestión en [src/gestion_datos.py](src/gestion_datos.py) y las pruebas unitarias en [tests/test_gestion_datos.py](tests/test_gestion_datos.py).

La documentación completa, representaciones JSON/YAML/XML, diseño de endpoints y evidencias se encuentran en [docs/practica-07/README.md](docs/practica-07/README.md).


# Práctica 3: Primer programa de Python para representar información de dispositivos

## 1. Propósito
En esta práctica se desarrolló un programa en Python (`dispositivos.py`) para representar, organizar y manipular datos básicos de dispositivos de red (como Routers y Switches) pertenecientes a la topología simulada en GNS3 de la Práctica 2, como paso previo a la automatización con librerías externas.

---

## 2. Conceptos Utilizados
* **Variables:** Almacenan valores individuales como el nombre o la dirección IP de un dispositivo.
* **Tipos de datos:** Cadenas de texto (`string`) para nombres e IPs, y estados operativos.
* **`print()`:** Función para mostrar la información formateada en consola.
* **Diccionarios (`dict`):** Estructura clave-valor para agrupar las propiedades de un solo dispositivo de red.
* **Listas (`list`):** Colección ordenada de diccionarios para representar toda la infraestructura.
* **Ciclo `for`:** Recorre automáticamente cada dispositivo dentro de la lista para procesarlo.
* **Condicional `if`:** Evalúa condiciones (p. ej., verificar si un dispositivo está "Activo").
* **Funciones (`def`):** Bloques de código reutilizables para modularizar la impresión y búsqueda de datos.

---

## 3. Dispositivos Representados

| Dispositivo | Tipo | Dirección IP | Estado | Función |
| :--- | :--- | :--- | :--- | :--- |
| R1 | Router | 10.1.1.1 | Activo | Enrutamiento |
| R2 | Router | 10.1.1.2 | Activo | Enrutamiento |
| S1 | Switch | 10.1.1.3 | Activo | Conectividad |

---

## 4. Preguntas de Análisis y Respuestas

### 1. ¿Por qué es útil representar la información de los dispositivos mediante un programa?
Porque permite organizar, almacenar y consultar la información de los dispositivos de forma rápida, sencilla y estructurada, sirviendo como base para futuras tareas de automatización de redes.

### 2. ¿Qué ventaja ofrece utilizar un diccionario para representar un dispositivo?
Permite agrupar todos los datos relacionados con un dispositivo en una sola estructura utilizando parejas de clave-valor, lo que facilita el acceso y modificación de sus atributos específicos.

### 3. ¿Qué ventaja ofrece utilizar una lista para representar varios dispositivos?
Permite almacenar múltiples dispositivos en una misma estructura ordenada, facilitando recorrerlos, procesarlos y administrarlos en conjunto mediante ciclos y funciones.

### 4. ¿Qué tarea permite realizar el ciclo `for`?
Recorrer automáticamente cada uno de los elementos de la lista y ejecutar un bloque de acciones determinado sin necesidad de duplicar código.

### 5. ¿Para qué se utilizó la estructura `if`?
Para evaluar condiciones, como verificar si el estado del dispositivo es "Activo" o "Fuera de servicio" y mostrar avisos distintos según la condición.

### 6. ¿Qué ventaja tiene utilizar una función?
Permite reutilizar código, mejorar la organización del programa, facilitar su mantenimiento y evitar repetir las mismas instrucciones de impresión.

### 7. ¿Qué información de los dispositivos podría obtener automáticamente un programa en una etapa posterior?
Direcciones IP, nombres, estado operativo, uso de CPU/memoria, versión del sistema operativo, interfaces activas, rutas configuradas y estadísticas de tráfico.

### 8. ¿Qué diferencia existe entre representar información de un dispositivo y obtener esa información directamente desde el dispositivo?
Representar información implica usar datos estáticos definidos manualmente en el código. Obtener información directamente implica conectarse al equipo real a través de la red para consultar datos dinámicos y en tiempo real.

### 9. ¿Cómo podría evolucionar este programa para convertirse en una herramienta de automatización de redes?
Incorporando librerías de automatización como Netmiko, Paramiko o NAPALM para realizar conexiones SSH automáticas, ejecutar comandos, recopilar información en tiempo real y aplicar configuraciones masivas.

### 10. ¿Qué relación existe entre esta práctica, la Práctica 2 y las siguientes prácticas del proyecto integrador?
La Práctica 2 definió la topología física/simulada en GNS3. La Práctica 3 representa dicha topología en código de Python. Las prácticas futuras utilizarán este modelo para interactuar directamente con los dispositivos simulados.

---

## 5. Evidencias
* Capturas de pantalla de la ejecución del programa y de la estructura del código en Visual Studio Code.

---

## 6. Problemas y Soluciones

| Problema | Causa | Solución |
| :--- | :--- | :--- |
| Dificultad con la ejecución de GNS3 en algunas laptops | Limitaciones de rendimiento en equipos individuales | Se colaboró en equipo dentro del aula para completar las pruebas |
| Errores de sintaxis al estructurar diccionarios o ciclos | Olvido temporal de la sintaxis de Python | Se revisaron ejemplos previos y apuntes para corregir la estructura |

---

## 7. Conclusión
Durante esta práctica se reforzaron conceptos clave de programación en Python como listas, diccionarios, estructuras condicionales y ciclos aplicados al entorno de redes. Aunque todavía no se realiza una conexión directa con los equipos de GNS3, este programa sienta las bases lógicas necesarias para que en las siguientes etapas del proyecto integrador se puedan automatizar tareas de consulta, monitoreo y configuración de dispositivos de red de manera eficiente.
### Práctica 4


## Parte 6. Análisis de un problema técnico hipotético

| Elemento                                               | Respuesta del equipo                                                                                                                                                                   |
| ------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Problema identificado**                              | El programa muestra los dispositivos disponibles, pero no encuentra un dispositivo cuando se busca por su nombre.                                                                      |
| **Palabras clave para realizar la búsqueda**           | Python, buscar dispositivo por nombre, comparación de cadenas, diccionarios, listas y manejo de errores.                                                                               |
| **Documentación o comunidad que consultarían primero** | La documentación oficial de Python: https://docs.python.org/3/                                                                                                                         |
| **Información que revisarían en el código**            | Revisaría la función de búsqueda, las variables que almacenan los nombres, las condiciones `if` y la forma en que se comparan los nombres ingresados con los dispositivos disponibles. |
| **Tipo de ejemplo o solución que buscarían**           | Un ejemplo de Python que recorra una lista o diccionario de dispositivos y compare el nombre solicitado con los nombres registrados.                                                   |
| **Cómo comprobarían que la solución funciona**         | Ejecutaría el programa buscando R1 y R2, después probaría con un nombre inexistente para comprobar que el programa responda correctamente en ambos casos.                              |
| **Cómo documentarían la solución encontrada**          | Registraría el problema, la causa identificada, los cambios realizados y las pruebas efectuadas, incluyendo capturas de pantalla de los resultados.                                    |


**Práctica 4**

Exploración de comunidades, documentación y recursos de colaboración

**Estado:** Completada.

Se investigaron y consultaron fuentes de documentación oficial y recursos de aprendizaje relacionados con Python, GNS3 y la automatización de redes.

Se exploraron comunidades técnicas, foros y sitios especializados para identificar soluciones, ejemplos de configuración y buenas prácticas aplicables al desarrollo del proyecto.

Se recopilaron enlaces, tutoriales y materiales de referencia que servirán como apoyo para la programación en Python y la implementación de escenarios de red en GNS3.

**Próximo paso:**
 Continuar con el desarrollo de programas en Python, aplicando los conocimientos adquiridos y utilizando la documentación y los recursos consultados para resolver problemas durante la implementación y pruebas del proyecto integrador.


## Práctica 5
### Mi primer script en Python para la automatización de redes
**Estado:** Completada.
 
### Objetivo
Implementar el primer proceso de automatización de red utilizando Python y Telnet para conectarse a un router Cisco en GNS3, enviar configuraciones de manera remota y verificar los cambios realizados en el dispositivo.
 
### Actividades realizadas
 
#### 1. Preparación del entorno
Se creó una nueva topología en GNS3 integrando un Network Automation Container (NAC), un router Cisco IOSv, un switch Cisco IOSvL2, un Ethernet Switch y una NAT Cloud.
 
Posteriormente se configuró el NAC para obtener una dirección IP automáticamente mediante DHCP y se verificó la conectividad entre todos los dispositivos de la topología.
 
#### 2. Configuración inicial del router
Se configuró el router R1 asignando una dirección IP a la interfaz GigabitEthernet0/0 y se realizaron pruebas de conectividad mediante comandos ping para comprobar la comunicación con el NAC.
 
#### 3. Habilitación del acceso Telnet
Para permitir la automatización, se configuraron credenciales de acceso en R1 y se habilitaron las líneas VTY para aceptar conexiones Telnet.
 
Asimismo, se configuró una contraseña para el modo privilegiado (enable) con el propósito de que el script pudiera realizar cambios administrativos en el dispositivo.
 
#### 4. Desarrollo del script de automatización
Se creó el archivo:
 
```text
src/automatizacion_telnet.py
```
 
Utilizando Python y la librería `telnetlib`.
 
El script permite:
 
- Conectarse automáticamente al router.
- Solicitar credenciales.
- Establecer una sesión Telnet.
- Acceder al modo enable.
- Entrar al modo de configuración global.
- Ejecutar comandos remotos.
- Cerrar la sesión automáticamente.
 
#### 5. Configuraciones automatizadas aplicadas
 
A través del script se ejecutaron las siguientes acciones:
 
- Creación de la interfaz Loopback0.
- Configuración de la IP 1.1.1.1/32.
- Creación de la interfaz Loopback1.
- Configuración de la IP 2.2.2.2/32.
- Configuración básica del protocolo OSPF área 0.
- Aplicación automática de configuraciones desde Python.
 
#### 6. Verificación de resultados
 
Para verificar el funcionamiento correcto de la automatización se utilizaron los siguientes comandos:
 
```bash
show ip interface brief
show ip protocols
debug telnet
show line
```
 
Los resultados mostraron que las interfaces Loopback fueron creadas correctamente y que el proceso OSPF quedó configurado en el router.
 
### Conceptos aplicados
 
- Variables y estructuras de datos en Python.
- Librerías de automatización.
- Protocolo Telnet.
- Configuración remota de dispositivos Cisco.
- Direccionamiento IP.
- Interfaces Loopback.
- OSPF.
- Automatización de infraestructura de red.
- Control de versiones mediante GitHub.
 
### Problemas y soluciones
 
| Problema | Causa | Solución |
|-----------|--------|----------|
| El NAC no obtenía dirección IPv4 | DHCP deshabilitado | Se modificó la configuración de red para utilizar DHCP |
| La conexión Telnet era rechazada | No existían credenciales de acceso | Se configuró usuario, contraseña y acceso VTY |
| No se podía ingresar al modo enable | No existía contraseña enable | Se configuró una contraseña enable |
| Problemas de conectividad | Configuración IP incompleta | Se verificó el direccionamiento y se realizaron pruebas de ping |
 
### Relación con las prácticas anteriores
 
Esta práctica representa la continuación del proyecto integrador desarrollado durante el curso.
 
- **Práctica 1:** Preparación de la estación de automatización de redes.
- **Práctica 2:** Construcción y configuración de la infraestructura de red en GNS3.
- **Práctica 3:** Representación lógica de dispositivos mediante programas en Python.
- **Práctica 4:** Investigación de documentación, comunidades técnicas y recursos de apoyo.
- **Práctica 5:** Automatización básica de configuraciones en un router Cisco utilizando Python y Telnet.
 
### Conclusión
 
Durante esta práctica se realizó la primera interacción real entre un programa en Python y un dispositivo de red. Mediante la librería `telnetlib` fue posible establecer una sesión Telnet con un router Cisco y automatizar la ejecución de comandos de configuración.
 
La actividad permitió comprender cómo la programación puede utilizarse para simplificar tareas repetitivas de administración de redes, reducir errores humanos y mejorar la eficiencia operativa. Además, se reforzaron conocimientos relacionados con conectividad, direccionamiento IP, protocolos de enrutamiento y automatización, estableciendo las bases necesarias para las siguientes fases del proyecto integrador.
 
### Estado de la práctica
 
**Práctica 05: Completada.**

## Práctica 6
### Más scripts en Python para la automatización de redes
**Estado:** Completada.

### Objetivo
Ampliar la experiencia de la Práctica 5 construyendo tres topologías distintas en GNS3 y desarrollando un script de Python independiente para cada una. Cada script se conecta al dispositivo por Telnet, envía comandos de configuración y consulta, y muestra la respuesta obtenida.

### Actividades realizadas

#### 1. Preparación del entorno
Se verificó el funcionamiento de GNS3, se abrió el repositorio `automatizacion-redes` en Visual Studio Code y se revisaron los scripts de la Práctica 5.

Como `telnetlib` fue retirada de la biblioteca estándar a partir de Python 3.13, se utilizó la librería **Netmiko** (con `device_type: cisco_ios_telnet`) como alternativa compatible. Netmiko se instaló junto con sus dependencias (Paramiko, ntc-templates, textfsm, entre otras).

#### 2. Topologías construidas en GNS3

| Topología | Dispositivos | Configuración principal |
|-----------|--------------|-------------------------|
| **1. Comunicación entre dos routers** | R1 y R2 | R1 Gi0/0: `10.10.12.1/30` · R2 Gi0/0: `10.10.12.2/30` |
| **2. Red LAN** | R-LAN, switch y PCs | R-LAN Gi0/1: `192.168.10.1/24` · PC1: `192.168.10.10/24`, gateway `192.168.10.1` |
| **3. Interconexión de dos redes** | R-CORE, switches y PCs | R-CORE Gi0/1: `192.168.1.1/24` · Gi0/2: `192.168.2.1/24` |

#### 3. Scripts desarrollados
Estructura dentro del repositorio:

```text
src/practica_06/
├── conexion_gns3.py
├── topologia_1_routers.py
├── topologia_2_lan.py
└── topologia_3_dos_redes.py
```

La función reutilizable `configurar_y_consultar()` (en `conexion_gns3.py`) realiza lo siguiente:

- Recibe los datos del dispositivo (nombre, tipo, host, puerto y credenciales).
- Establece la conexión Telnet con `ConnectHandler`.
- Entra al modo enable si existe contraseña `secret`.
- Envía los comandos de configuración con `send_config_set()`.
- Guarda la configuración con `save_config()`.
- Ejecuta los comandos de consulta con `send_command()` y muestra la salida.
- Captura errores con `try/except` y cierra la sesión automáticamente.

| Script | Función | Comandos de consulta |
|--------|---------|----------------------|
| `topologia_1_routers.py` | Configura hostname e interfaz de R1 y R2 y verifica la comunicación entre ellos | `show ip interface brief`, `ping 10.10.12.2` |
| `topologia_2_lan.py` | Configura la interfaz LAN del router R-LAN | `show ip interface brief`, `show running-config interface GigabitEthernet0/1` |
| `topologia_3_dos_redes.py` | Configura las dos interfaces que conectan las redes en R-CORE | `show ip interface brief`, `show ip route` |

#### 4. Procedimiento de ejecución

1. Iniciar la topología correspondiente en GNS3.
2. Verificar que el dispositivo esté activo y que exista conectividad hacia su IP y puerto.
3. Ejecutar el script desde la terminal de Visual Studio Code:

```bash
python src/practica_06/topologia_1_routers.py
python src/practica_06/topologia_2_lan.py
python src/practica_06/topologia_3_dos_redes.py
```

4. Observar la respuesta del programa.
5. Comprobar en la consola del dispositivo que los comandos se aplicaron.

#### 5. Verificación de resultados
- Se revisó la salida de cada script (`show ip interface brief`, `show ip route`, `show running-config`).
- Se comprobaron los parámetros de red en las PCs con `show ip`.
- Se realizaron pruebas de conectividad con `ping`: PC1 hacia su gateway `192.168.10.1` y PC2 hacia `10.10.12.1`, ambas exitosas.

### Conceptos aplicados

- Librería Netmiko y conexión Telnet.
- Funciones reutilizables y diccionarios en Python.
- Configuración de hostname e interfaces en routers Cisco.
- Direccionamiento IP y segmentación de redes.
- Consulta de interfaces y tabla de rutas.
- Control de versiones con Git y GitHub.

### Problemas y soluciones

| Problema | Causa | Solución |
|-----------|--------|----------|
| `telnetlib` no disponible | Fue retirada de la biblioteca estándar desde Python 3.13 | Se utilizó Netmiko como alternativa |
| Comandos como `no shut` y `hostname R1` marcados como inválidos en PC1 | Se escribieron comandos de router en la consola de una PC virtual (VPCS) | Se usó `ip` para asignar la dirección en las PCs y los comandos de configuración solo en los routers |
| `ping` entre PC5 y PC6 muestra "host not reachable" | Verificar configuración del gateway, estado de las interfaces del router y enlaces en la topología | *(completar con la solución aplicada)* |
| Dificultades al establecer la conexión Telnet | Direcciones IP o puertos incorrectos y credenciales mal configuradas | Se verificaron IP, puerto de consola en GNS3 y credenciales antes de ejecutar |

### Relación con las prácticas anteriores

- **Práctica 5:** Primer script de automatización con Python y Telnet.
  
- **Práctica 6:** Extensión a tres escenarios de red distintos, con scripts independientes y reutilización de una función común.

### Seguridad
Antes de subir los archivos al repositorio se verificó que los scripts no incluyeran contraseñas, tokens ni información sensible (los campos `username`, `password` y `secret` se dejaron vacíos).

### Conclusión
Esta práctica permitió ampliar los conocimientos sobre automatización de redes con Python. Se trabajó con tres topologías diferentes y se comprobó que cada escenario requiere configuraciones y comandos específicos según los dispositivos, las conexiones y las necesidades de la red. Los scripts permitieron configurar interfaces, consultar el estado de los dispositivos y revisar tablas de rutas, tareas que normalmente se harían de forma manual.

Para comprobar el funcionamiento se revisaron las respuestas de los dispositivos tras ejecutar los comandos, así como sus configuraciones directamente en las consolas. Automatizar con Python ahorra tiempo, reduce errores humanos y facilita repetir configuraciones.

Como mejoras futuras se propone un manejo de errores más completo, validación de las conexiones, mejor protección de credenciales, reportes de resultados y el uso de protocolos más seguros como SSH.

### Estado de la práctica

**Práctica 06: Completada.**

## Práctica 7: Gestión de datos y pruebas unitarias

**Estado: Completada.**

Objetivo

Desarrollar funciones para almacenar, consultar y validar información de dispositivos de red utilizando archivos JSON, así como verificar su correcto funcionamiento mediante pruebas unitarias.

Actividades realizadas
1. Creación de la estructura de datos

Se creó el archivo:

data/dispositivos.json


para almacenar la información de los dispositivos de red de forma organizada y persistente.

2. Desarrollo de funciones de gestión

Se implementó el archivo:

src/gestion_datos.py


**con funciones para:**

Leer dispositivos desde un archivo JSON.
Buscar dispositivos por identificador.
Validar la estructura y contenido de los datos.
Manejar la información de manera segura.
3. Desarrollo de pruebas unitarias

**Se creó el archivo:**

tests/test_gestion_datos.py


utilizando la biblioteca unittest de Python.

Las pruebas permitieron verificar:

La lectura correcta de los dispositivos.
La búsqueda de dispositivos por ID.
La validación de información válida e inválida.
El comportamiento esperado de las funciones ante distintos escenarios.
Conceptos aplicados
Python
JSON
Funciones
Diccionarios y listas
Validación de datos
Pruebas unitarias con unittest
Organización de proyectos
Control de versiones con Git y GitHub
Relación con las prácticas anteriores

Esta práctica da continuidad al trabajo realizado en las prácticas previas al permitir almacenar y administrar la información de los dispositivos de red representados y automatizados anteriormente. Además, establece las bases necesarias para desarrollar una API que utilice estos datos de forma estructurada.

**Conclusión**

Durante esta práctica se implementó un sistema de gestión de datos basado en archivos JSON para almacenar información de dispositivos de red. Asimismo, se desarrollaron funciones que permiten consultar y validar dicha información de manera organizada. Las pruebas unitarias desempeñaron un papel fundamental al garantizar que las funciones operaran correctamente y que los cambios realizados no afectaran el comportamiento esperado del programa. Gracias a esta práctica se fortalecieron los conocimientos relacionados con el manejo de datos, la validación de información y la verificación automática del software, sentando las bases para la integración posterior de servicios web y APIs.

Estado de la práctica

**Práctica 07: Completada.**

## Práctica 8
### Desarrollo de una API REST con Flask para la administración de dispositivos

**Estado:** Completada.

### Objetivo

Desarrollar una API REST utilizando Flask para administrar dispositivos de red mediante operaciones CRUD (Create, Read, Update y Delete), almacenando la información en un archivo JSON y aplicando pruebas unitarias para verificar el correcto funcionamiento de las funciones implementadas.

### Actividades realizadas

#### 1. Preparación del entorno

- Se verificó la instalación de Python y Visual Studio Code.
- Se activó el entorno virtual del proyecto.
- Se instaló la biblioteca Flask.
- Se actualizó el archivo `requirements.txt`.
- Se comprobó la importación correcta de Flask.
- Se verificó la existencia del archivo `data/dispositivos.json`.

#### 2. Organización del proyecto

Se agregó la siguiente estructura:

```text
src/
├── api/
│   └── app.py
├── gestion_datos.py

data/
└── dispositivos.json

tests/
├── test_gestion_datos.py
└── test_api_dispositivos.py

docs/
└── practica-08/
    └── README.md
```

#### 3. Desarrollo de la API

Se implementó una aplicación Flask capaz de administrar dispositivos de red almacenados en formato JSON.

La API incluye los siguientes endpoints:

| Método | Endpoint | Descripción |
|----------|----------|----------|
| GET | / | Verifica el funcionamiento de la API |
| GET | /api/dispositivos | Consulta todos los dispositivos |
| GET | /api/dispositivos/<id> | Consulta un dispositivo específico |
| POST | /api/dispositivos | Registra un nuevo dispositivo |
| PUT | /api/dispositivos/<id> | Actualiza un dispositivo existente |
| DELETE | /api/dispositivos/<id> | Elimina un dispositivo |

#### 4. Operaciones CRUD implementadas

**Create (POST)**

Permite registrar nuevos dispositivos en el archivo JSON.

**Read (GET)**

Permite consultar todos los dispositivos o un dispositivo específico mediante su identificador.

**Update (PUT)**

Permite modificar la información de dispositivos previamente registrados.

**Delete (DELETE)**

Permite eliminar dispositivos del archivo JSON.

#### 5. Persistencia de datos

Toda la información se almacena en:

```text
data/dispositivos.json
```

Los cambios realizados mediante la API permanecen guardados incluso después de reiniciar la aplicación.

#### 6. Pruebas realizadas

Se verificó el correcto funcionamiento de:

- Consulta de todos los dispositivos.
- Consulta individual por identificador.
- Registro de nuevos dispositivos.
- Actualización de registros existentes.
- Eliminación de dispositivos.
- Validación de datos incorrectos.
- Manejo de identificadores inexistentes.

También se ejecutaron nuevamente las pruebas unitarias previamente desarrolladas:

```bash
python -m unittest discover -s tests -v
```

confirmando el correcto funcionamiento de las funciones de lectura, búsqueda y validación.

#### 7. Tecnologías utilizadas

- Python 3
- Flask
- JSON
- Visual Studio Code
- Git y GitHub
- PowerShell

### Relación con las prácticas anteriores

- **Práctica 5:** Automatización básica mediante scripts Python y Telnet.
- **Práctica 6:** Automatización de múltiples topologías utilizando Netmiko.
- **Práctica 7:** Gestión de datos, validaciones y pruebas unitarias.
- **Práctica 8:** Integración de una API REST para administrar los dispositivos mediante servicios web.

### Conclusión

Durante esta práctica se desarrolló una API REST funcional utilizando Flask para administrar dispositivos de red mediante operaciones CRUD. Flask permitió crear endpoints capaces de recibir solicitudes HTTP y devolver respuestas en formato JSON, facilitando la comunicación entre el cliente y la aplicación.

Se comprendieron las diferencias entre los métodos HTTP utilizados en una API: GET para consultar información, POST para crear registros, PUT para actualizar datos existentes y DELETE para eliminar registros. Cada uno de estos métodos fue implementado y probado satisfactoriamente dentro del proyecto.

La comunicación entre el cliente y la API se realiza mediante solicitudes HTTP, mientras que la información se intercambia utilizando JSON, un formato ligero y ampliamente utilizado para compartir datos entre aplicaciones de forma estructurada.

La información de los dispositivos se conserva gracias al archivo `dispositivos.json`, permitiendo mantener los cambios realizados incluso después de reiniciar el servidor. Durante el desarrollo se enfrentaron retos relacionados con la validación de datos, la implementación de rutas HTTP y la integración con Git y GitHub, los cuales fueron resueltos mediante pruebas y depuración del código.

Finalmente, se concluye que disponer de una API para administrar dispositivos de red ofrece ventajas importantes, como centralizar la información, facilitar la automatización, mejorar la administración de los recursos y permitir futuras integraciones con otras herramientas de monitoreo y gestión de infraestructura.

### Estado de la práctica

**Práctica 08: Completada.**


## Práctica 9

### Pruebas, validación y sistema de automatización

**Estado:** Completada.

### Objetivo

Validar el correcto funcionamiento del sistema de automatización de infraestructura digital mediante la ejecución de pruebas funcionales y de integración, verificando la comunicación entre los componentes desarrollados durante el proyecto. Asimismo, comprobar la correcta operación de los scripts de automatización, la gestión de dispositivos mediante la API REST y la integridad de la información almacenada, garantizando que el sistema cumpla con los requisitos establecidos para la administración automatizada de la infraestructura de red.

### Actividades realizadas

- Ejecución de pruebas de conectividad en la infraestructura simulada.
- Verificación del funcionamiento de los scripts de automatización desarrollados en Python.
- Validación de operaciones CRUD mediante la API REST.
- Pruebas de endpoints utilizando Postman.
- Comprobación de respuestas HTTP y manejo de errores.
- Validación de la información almacenada en formato JSON.
- Integración de todos los componentes desarrollados durante las prácticas anteriores en un único sistema funcional.

### Pruebas realizadas

#### Pruebas de Conectividad

- Verificación de comunicación entre routers.
- Comprobación del estado de las interfaces.
- Validación de conectividad entre redes LAN.
- Revisión de tablas de enrutamiento.

#### Pruebas de Automatización

- Conexión remota mediante Telnet.
- Ejecución automatizada de comandos Cisco IOS.
- Configuración automática de dispositivos de red.

#### Pruebas de API

- Método GET para consulta de información.
- Método POST para creación de dispositivos.
- Método PUT para actualización de registros.
- Método DELETE para eliminación de dispositivos.
- Verificación de códigos HTTP.
- Manejo de excepciones y errores.

#### Pruebas Unitarias

- Validación de funciones y métodos.
- Comprobación de resultados esperados.
- Pruebas de integridad de datos.

### Resultados Obtenidos

Se comprobó que el sistema funciona de manera correcta e integrada, permitiendo automatizar tareas de administración de red, centralizar la información de los dispositivos, realizar consultas y configuraciones de forma eficiente y administrar los datos mediante una API REST funcional. Los resultados obtenidos demuestran que la solución desarrollada satisface los objetivos planteados para el proyecto.

### Conclusión

La Práctica 9 permitió validar e integrar todos los componentes desarrollados durante la asignatura. Las pruebas realizadas confirmaron la estabilidad y funcionalidad del sistema, demostrando que la combinación de Python, GNS3, JSON y Flask puede utilizarse para construir soluciones de automatización de infraestructura digital. Además, se fortalecieron conocimientos relacionados con redes, programación, pruebas de software, desarrollo de APIs y administración automatizada de dispositivos.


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
