# Alke Web Base

Una aplicación web básica construida con el framework Django para el Módulo 6 de Alkemy, estructurada bajo el patrón Modelo-Plantilla-Vista (MTV). Demuestra la correcta implementación de rutas, vistas, plantillas y archivos estáticos.

## Requisitos

- **Python:** 3.x
- **Framework:** Django (última versión estable gratuita, ej: ^5.0)
- **Editor Recomendado:** Visual Studio Code (VS Code)

## Pasos de Instalación y Ejecución

1. **Descomprimir / Clonar el proyecto**:
   Asegúrate de estar en el directorio raíz del proyecto (`alke_web_base`).

2. **Crear Entorno Virtual (venv)**:
   ```bash
   python -m venv venv
   ```

3. **Activar Entorno Virtual**:
   - **Windows:** `venv\Scripts\activate`
   - **Linux/Mac:** `source venv/bin/activate`

4. **Instalar Dependencias**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Aplicar Migraciones Base** (Opcional, pero recomendado):
   ```bash
   python manage.py migrate
   ```

6. **Ejecutar el Servidor de Desarrollo**:
   ```bash
   python manage.py runserver
   ```

### URL de Acceso
Una vez el servidor esté corriendo, accede a:
👉 **[http://127.0.0.1:8000/](http://127.0.0.1:8000/)**

---

## Usuarios de Demostración

Para probar el inicio de sesión (`/login/`) y las credenciales operativas en la base de datos local SQLite, se han creado los siguientes usuarios de prueba genéricos. Puedes inyectarlos ejecutando `python migrate_users.py` después de migrar la base de datos.

| Usuario | Contraseña | Nombre Completo | Email |
| :--- | :--- | :--- | :--- |
| **carlos** | `password123` | Carlos Pizarro | carlos@alke.com |
| **ana** | `password123` | Ana García | ana@alke.com |
| **bob** | `password123` | Bob Builder | bob@alke.com |

---

## Estructura de Carpetas del Proyecto

```text
alke_web_base/
├── alke_web_base/         # Carpeta de configuración del proyecto
│   ├── __init__.py
│   ├── settings.py        # Configuraciones (apps, templates, static, etc.)
│   ├── urls.py            # Enrutador principal (include)
│   ├── asgi.py
│   └── wsgi.py
├── main/                  # Aplicación principal
│   ├── migrations/
│   │   └── __init__.py
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py            # Configuración de la app
│   ├── models.py
│   ├── tests.py
│   ├── urls.py            # Enrutador de la app
│   └── views.py           # Controladores/Vistas (render de HTML)
├── static/                # Archivos estáticos globales
│   └── css/
│       └── styles.css     # Estilos de la aplicación
├── templates/             # Plantillas HTML globales
│   └── index.html
├── manage.py              # Script interactivo de Django
├── requirements.txt       # Dependencias
└── README.md              # Documentación y guía
```

---

## Flujo Petición-Respuesta de Django (6 Pasos)

1. **Petición del Usuario**: El navegador del usuario realiza una solicitud HTTP (GET) a una URL, por ejemplo: `http://127.0.0.1:8000/`.
2. **Recepción en el Proyecto (`urls.py` principal)**: Django recibe la solicitud y la pasa al archivo `alke_web_base/urls.py`, el cual revisa sus patrones definidos.
3. **Delegación a la App (`urls.py` de la app)**: Al coincidir la ruta base (`''`), mediante la función `include`, el flujo se delega al archivo de rutas específico de la aplicación: `main/urls.py`.
4. **Asignación a la Vista (`views.py`)**: `main/urls.py` identifica que la ruta vacía se asocia a la vista `home`, e invoca esta función ubicada en `main/views.py`.
5. **Renderización de la Plantilla**: La función `home` recibe el objeto `request` y utiliza la función `render()` para cargar el archivo `templates/index.html`. Aquí, se inyectan variables de contexto (ej. `{{ titulo }}`) y se cargan recursos estáticos (CSS) con `{% load static %}`.
6. **Respuesta HTTP**: Una vez el documento HTML está completamente ensamblado con sus variables y estilos asociados, Django lo retorna al navegador del usuario como una respuesta `HTTP 200 OK`, mostrando la interfaz completa y estilizada en pantalla.

---

## Qué se verá en el Navegador

Al levantar el servidor y acceder a la URL principal, el usuario observará una **interfaz moderna, oscura y con detalles amarillos corporativos**, que incluye:

1. Un **encabezado centrado** con el gran título "Alke Web Base" en color principal y una descripción secundaria.
2. Un **tarjeta central flotante (card)** que presenta el título renderizado dinámicamente ("Bienvenido a Alke Web Base") y un párrafo descriptivo sobre la aplicación.
3. Un **cuadro de información destacado** (Info-box) remarcado con el color principal del proyecto, enlistando los cuatro pilares fundamentales cumplidos (Proyecto configurado, Enrutamiento jerárquico, Vistas MTV y Archivos Estáticos cargados exitosamente).
4. Un **pie de página** discreto indicando la información requerida del autor, en este caso: Carlos Pizarro Layana | Año 2026 | Módulo 6.

Todo esto envuelto en una estética superior y adaptativa gestionada por el archivo estático `styles.css`.

---

## Sobre la Autoría y Licencia

- **Autor:** Carlos Pizarro Layana
- **Año:** 2026
- **Módulo:** 6 — Desarrollo Web con Django: Fundamentos
- **Programa:** Alkemy
- **Licencia:** Uso académico / educativo (Libre para distribución y modificación en contexto de aprendizaje).
