## Descripcion
Desarrollo FastAPI para recibir contactos desde un webhook, almacenarlos en base de datos y ejecutar procesos en segundo plano:

Guardado en Google Sheets
Envío de correo electrónico
Creación de tareas en Notion


## Requisitos
Python 3.10+
pip actualizado


## Configuracion
Colocar los siguientes archivos en la raíz del proyecto:

credentials.json → credenciales de Google Sheets
.env → variables de entorno (email, API keys, etc.)

Ejemplo de .env:
EMAIL_USER=email
EMAIL_PASS=AppPassword

NOTION_API_KEY=ApiKeyNotion
NOTION_DB_ID=ID_DB_Notion

Campos en Notion
-Name
-Email
-Message

## Instalación
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt

```

## Ejecución
```bash
python -m uvicorn app:app --reload --port 8010
```
Cargar fastAPI http://localhost:8010/docs.


## Endpoints
-Crear contacto

POST /webhook/contact

Body:

{
  "name": "Juan Perez",
  "email": "juan@email.com",
  "message": "Hola, quiero información"
}
-Obtener todos los contactos

GET /contacts

-Obtener contacto por email

GET /contacts/{email}


## Validaciones
Nombre: mínimo 2 caracteres, solo letras
Email: formato válido
Mensaje: mínimo 5 caracteres y no vacío


## Arquitectura
FastAPI → API REST
SQLAlchemy → ORM
SQLite → Base de datos
BackgroundTasks → tareas async 


## Procesos en segundo plano
Al crear un contacto se ejecutan:

Guardado en Google Sheets
Envío de correo
Creación de tarea en Notion


## Manejo de errores
La API devuelve:

400 → errores de validación
404 → recurso no encontrado
500 → error interno


## Autor
Proyecto desarrollado por Jaime Piñeros.





