# Nube Verde – Backend API

## 1. Descripción del proyecto

Nube Verde Backend es una API desarrollada con FastAPI para consultar, validar, procesar y analizar las lecturas de consumo energético almacenadas en Firebase Realtime Database.

El backend funciona como intermediario entre la base de datos y el dashboard web del proyecto, proporcionando información estructurada para su visualización y análisis.

## 2. Arquitectura

El flujo de información del proyecto es el siguiente:

**Simulador IoT → Firebase Realtime Database → FastAPI Backend → Dashboard Web**

- **Simulador IoT:** genera lecturas de los dispositivos de monitoreo energético.
- **Firebase Realtime Database:** almacena las lecturas generadas.
- **FastAPI Backend:** consulta, valida y procesa la información.
- **Dashboard Web:** consume los endpoints de la API para presentar los resultados.

## 3. Tecnologías utilizadas

- Python 3.13
- FastAPI
- Uvicorn
- Firebase Admin SDK
- Firebase Realtime Database
- Pydantic
- Python Dotenv
- Pytest

## 4. Estructura del proyecto

```text
nube-verde-backend/
│
├── app/
│   ├── core/
│   │   └── firebase.py
│   ├── models/
│   │   └── lectura.py
│   ├── routes/
│   ├── services/
│   │   ├── integridad.py
│   │   ├── procesamiento.py
│   │   └── validacion.py
│   └── main.py
│
├── tests/
│   ├── test_api_lecturas.py
│   ├── test_integridad.py
│   └── test_procesamiento.py
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 5. Requisitos previos

Para ejecutar el backend localmente se necesita:

- Python 3.13 o compatible.
- Acceso a Firebase Realtime Database.
- Credenciales de una cuenta de servicio de Firebase Admin SDK.
- Git.

## 6. Configuración del entorno

### 6.1. Clonar el repositorio

```bash
git clone https://github.com/sanchezceci55-collab/nube-verde-backend.git
cd nube-verde-backend
```

### 6.2. Crear el entorno virtual

Windows PowerShell:

```powershell
python -m venv .venv
```

Activar el entorno:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 6.3. Instalar dependencias

```powershell
pip install -r requirements.txt
```

### 6.4. Configurar Firebase

Crear el archivo `.env` en la raíz del proyecto:

```dotenv
FIREBASE_DATABASE_URL=URL_DE_FIREBASE
FIREBASE_CREDENTIALS=firebase-service-account.json
```

Colocar el archivo de credenciales descargado desde la consola de Firebase en la raíz del proyecto.

El archivo `firebase-service-account.json` contiene información sensible y no debe publicarse en el repositorio.

El archivo `.env.example` sirve como referencia para las variables requeridas.

**Nota:** Para despliegues en Azure App Service se contempla utilizar la variable de entorno `FIREBASE_CREDENTIALS_JSON`, que permitirá proporcionar las credenciales sin depender de un archivo local.

## 7. Ejecución del backend

Iniciar el servidor FastAPI:

```powershell
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

La API estará disponible en:

```text
http://127.0.0.1:8000
```

### Documentación interactiva

FastAPI proporciona documentación automática mediante Swagger UI:

```text
http://127.0.0.1:8000/docs
```

También está disponible la documentación alternativa:

```text
http://127.0.0.1:8000/redoc
```

## 8. Endpoints disponibles

Todos los endpoints implementados actualmente utilizan el método HTTP GET.

| Endpoint | Descripción |
|---|---|
| `/` | Información general y estado del servicio. |
| `/health` | Comprueba que la API responde. |
| `/lecturas` | Recupera las lecturas almacenadas en Firebase. |
| `/lecturas/validar` | Realiza validaciones estructurales de las lecturas. |
| `/lecturas/validar-negocio` | Ejecuta validaciones estructurales y reglas de negocio. |
| `/lecturas/procesar` | Procesa las lecturas que superan las validaciones. |
| `/lecturas/integridad` | Analiza la integridad de los ciclos y dispositivos. |

### 8.1. Validación de disponibilidad

```http
GET /
GET /health
```

Permiten verificar que el servicio está operativo.

### 8.2. Consulta de lecturas

```http
GET /lecturas
```

Recupera los registros almacenados en Firebase Realtime Database.

### 8.3. Validación estructural

```http
GET /lecturas/validar
```

Valida la estructura de las lecturas utilizando el modelo Pydantic y presenta un resumen de errores.

### 8.4. Validación de reglas de negocio

```http
GET /lecturas/validar-negocio
```

Ejecuta las validaciones estructurales y posteriormente las reglas de negocio definidas para las lecturas.

### 8.5. Procesamiento energético

```http
GET /lecturas/procesar
```

Procesa las lecturas estructuralmente válidas y que cumplen las reglas de negocio.

### 8.6. Análisis de integridad

```http
GET /lecturas/integridad
```

Analiza los registros recuperados, identifica lecturas inválidas y evalúa la integridad de los ciclos de los dispositivos.

### Manejo de errores

La API contempla respuestas de error cuando no es posible consultar Firebase (HTTP 503) y cuando ocurre un error interno durante las operaciones (HTTP 500).

## 9. Ejecución de pruebas

El proyecto utiliza Pytest para validar los componentes del backend.

Ejecutar la suite completa:

```powershell
python -m pytest -v --import-mode=prepend
```

Las pruebas están organizadas en:

- `test_api_lecturas.py`: pruebas de los endpoints de consulta.
- `test_integridad.py`: pruebas del análisis de integridad.
- `test_procesamiento.py`: pruebas del procesamiento de lecturas y duplicados.

## 10. Seguridad y manejo de credenciales

- No publicar el archivo `.env`.
- No publicar `firebase-service-account.json`.
- Mantener las credenciales fuera del control de versiones.
- Utilizar variables de entorno para configurar los secretos en los entornos de despliegue.
- No incluir credenciales reales en la documentación.

## 11. Despliegue

El backend se está preparando para su publicación en Microsoft Azure App Service sobre Linux.

La configuración de despliegue utilizará las variables de entorno de la plataforma para proporcionar los parámetros de conexión y las credenciales de Firebase.

La configuración definitiva de Azure se documentará una vez completada y validada la publicación del servicio.

---

**Proyecto:** Nube Verde
**Componente:** Backend API
**Framework:** FastAPI
**Base de datos:** Firebase Realtime Database
**Versión de API:** 1.0.0