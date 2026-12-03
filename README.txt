# Sistema de Gestión de Lotes y Ventas

## 1. Descripción del proyecto

Este proyecto es una aplicación de escritorio para gestionar lotes, compradores y ventas.

Está desarrollado con:

- **Python:** lenguaje principal.
- **CustomTkinter:** interfaz gráfica de escritorio.
- **FastAPI:** API que conecta la interfaz gráfica con la base de datos.
- **SQLite:** sistema de gestión de base de datos.
- **Pydantic:** validación de los datos que recibe la API.
- **Requests:** comunicación entre la interfaz gráfica y la API.
-**Uvicorn:** Funciona como un servidor web ASGI ultrarrápido para Python.

La aplicación utiliza una arquitectura en la que la interfaz gráfica realiza las solicitudes a la API, y esta se encarga de procesar los datos y comunicarse con la base de datos.

---

## 2. Requisitos previos

Para ejecutar el proyecto se necesita:

- Tener Python instalado (se utilizó Python 3.13).
- Tener acceso a Internet para instalar las dependencias.
- Tener el proyecto descargado en la computadora.

Para comprobar que Python está instalado, abrir una terminal y ejecutar:

python --version

Si el comando no funciona, probar:

py --version


## 3. Instalación y configuración

### Paso 1: Descargar el proyecto

Descargar el repositorio desde GitHub y descomprimirlo, o clonarlo utilizando:

git clone https://github.com/baaasr/ProyectoLasorsaLasorsa2026.git

Ingresar a la carpeta del proyecto:


cd ProyectoLasorsaLasorsa2026


### Paso 2: Crear un entorno virtual

El entorno virtual permite instalar las librerías necesarias para este proyecto sin modificar las instalaciones generales de Python de la computadora.

Ejecutar:

python -m venv .venv


### Paso 3: Activar el entorno virtual

En Windows, utilizando PowerShell:

.\.venv\Scripts\Activate.ps1

Si Windows no permite ejecutar el comando por restricciones de seguridad, utilizar:

Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

Luego volver a ejecutar el comando de activación.

Cuando el entorno esté activo, aparecerá `(.venv)` al comienzo de la línea de la terminal.

### Paso 4: Instalar las dependencias

Con el entorno virtual activado, ejecutar:


python -m pip install --upgrade pip

Después, instalar todas las librerías necesarias:


pip install -r requirements.txt

El archivo `requirements.txt` contiene las dependencias y sus versiones:

- customtkinter
- fastapi
- pydantic
- uvicorn
- requests

Una vez finalizada la instalación, el proyecto estará listo para ejecutarse.

---

## 4. Ejecución de la aplicación

Para utilizar el sistema es necesario abrir **dos terminales diferentes** en Visual Studio Code.

Esto se debe a que el proyecto está dividido en dos partes:

- El **backend**, que ejecuta la API y se comunica con la base de datos.
- El **frontend**, que muestra la interfaz gráfica y permite interactuar con el sistema.

Ambas partes deben estar ejecutándose al mismo tiempo.

### Terminal 1: iniciar el backend (API)

Abrir la primera terminal, ubicarse en la carpeta del proyecto y activar el entorno virtual:

```powershell
.\.venv\Scripts\Activate.ps1
```

Ejecutar:

python main.py

Esto inicia el servidor de FastAPI en:

`http://127.0.0.1:8000`

Al iniciarse, el sistema inicializa la base de datos.

Para consultar y probar los "endpoints" de la API desde el navegador, ingresar a:

`http://127.0.0.1:8000/docs`

**Importante:** esta terminal debe permanecer abierta mientras se utiliza la aplicación.

### Terminal 2: iniciar el frontend (interfaz gráfica)

Abrir una segunda terminal en Visual Studio Code.

También se debe activar el entorno virtual:

```powershell
.\.venv\Scripts\Activate.ps1
```

Luego ejecutar:

python run_gui.py

Esto abre la ventana principal del sistema.

La interfaz gráfica se comunica con la API que se inició en la primera terminal para consultar, registrar, modificar y eliminar información.

**Importante:** primero debe iniciarse el backend y después el frontend. Si se cierra la terminal del backend, la interfaz gráfica dejará de poder comunicarse con la API.

---

## 5. Funcionamiento de la aplicación

La aplicación cuenta con tres secciones principales: Lotes, Compradores y Ventas.

### 5.1. Sección Lotes

Permite administrar los lotes disponibles en el sistema.

Desde esta sección se puede:

- **Guardar:** registrar un lote nuevo ingresando su código, zona, superficie, disponibilidad y precio por metro cuadrado.
- **Editar:** seleccionar un lote existente para cargar sus datos en el formulario y modificar su información.
- **Eliminar:** borrar un lote del sistema, previa confirmación.
- **Actualizar:** volver a cargar el listado de lotes para mostrar los datos actualizados.

Los lotes se muestran en tarjetas con su información correspondiente.

### 5.2. Sección Compradores

Permite administrar la información de los compradores.

Para registrar un comprador se deben completar los campos correspondientes:

- Apellido y nombre.
- DNI.
- Domicilio.
- Teléfono.
- Correo electrónico.

Botones y funciones:

- **Guardar Comprador:** registra un nuevo comprador. El apellido y nombre y el DNI son obligatorios.
- **Eliminar:** permite eliminar un comprador previa confirmación.
- **Lista de Compradores:** muestra los compradores registrados y sus datos.

### 5.3. Sección Ventas

Permite registrar nuevas ventas y consultar el historial.

Para generar una venta se deben seleccionar los siguientes datos:

- **Comprador:** se puede buscar y seleccionar un comprador de la lista.
- **Lote:** permite buscar y seleccionar un lote que se encuentre disponible.
- **Vendedor:** se selecciona uno de los vendedores registrados.
- **Fecha de venta:** se completa automáticamente con la fecha actual.
- **Forma de pago:** permite elegir entre Efectivo y Cuotas.

Botones y funciones:

- **Confirmar Venta:** valida los datos seleccionados y envía la operación a la API para registrarla.
- **Registro de Ventas:** muestra las ventas realizadas, incluyendo el código de venta, lote, fecha, comprador, vendedor, total y forma de pago.

Cada operación de venta corresponde a un único lote.

Cuando una venta se registra correctamente, el lote deja de estar disponible para futuras ventas.

La aplicación también verifica que se hayan seleccionado los datos obligatorios antes de confirmar la operación.


## 6. Cómo cerrar la aplicación

Para cerrar correctamente el sistema:

1. Cerrar la ventana de la interfaz gráfica.
2. Volver a la terminal donde se está ejecutando el backend.
3. Presionar `CTRL + C` para detener el servidor.

La próxima vez que se quiera utilizar la aplicación, se deben repetir los pasos de ejecución de las dos terminales.