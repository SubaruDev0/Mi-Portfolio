# Rutas del sistema (Path es más moderno que os.path)
from pathlib import Path
import os

# Librería para leer variables de entorno (.env)
from decouple import config

# Librería para conectar con PostgreSQL en Render
import dj_database_url

# Directorio base del proyecto (raíz)
BASE_DIR = Path(__file__).resolve().parent.parent

# Clave secreta: se lee del archivo .env (nunca debe estar en el código)
SECRET_KEY = config('SECRET_KEY')

# Modo debug: True en desarrollo, False en producción (Render)
DEBUG = config('DEBUG', default=False, cast=bool)

# Hosts permitidos: en producción debes poner tu dominio de Render
ALLOWED_HOSTS = config('ALLOWED_HOSTS', default='').split(',')

# Aplicaciones instaladas: las que vienen por defecto + tus apps
INSTALLED_APPS = [
    'django.contrib.admin',      # panel de administración
    'django.contrib.auth',       # sistema de usuarios
    'django.contrib.contenttypes',
    'django.contrib.sessions',   # sesiones (para mensajes)
    'django.contrib.messages',   # mensajes flash (ej: "¡enviado!")
    'django.contrib.staticfiles', # servir CSS/JS/imagenes
    'pages',                     # tu app de inicio
    'contact',                   # tu app de contacto
]

# Capas intermedias que procesan cada request/response
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',  # protección contra ataques
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# Archivo principal de URLs del proyecto
ROOT_URLCONF = 'core.urls'

# Configuración de plantillas (dónde buscar HTML)
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'templates')],  # carpeta raíz de templates
        'APP_DIRS': True,  # también busca en cada app/templates/
        'OPTIONS': {
            'context_processors': [  # datos que siempre están disponibles en templates
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

# Punto de entrada para servidores web (como Gunicorn)
WSGI_APPLICATION = 'core.wsgi.application'

# Base de datos: usa PostgreSQL en Render, SQLite en local
DATABASES = {
    'default': dj_database_url.config(
        default=config('DATABASE_URL', default='sqlite:///db.sqlite3')
    )
}

# Validación de contraseñas (no relevante para portfolio, pero obligatorio)
AUTH_PASSWORD_VALIDATORS = [ ... ]

# Idioma y zona horaria
LANGUAGE_CODE = 'es-es'
TIME_ZONE = 'UTC'
USE_I18N = True   # internacionalización
USE_TZ = True     # zonas horarias

# Archivos estáticos (CSS, JS, imágenes)
STATIC_URL = '/static/'                     # URL pública
STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static')]  # directorio local
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')    # donde collectstatic pone todo

# Tipo de campo por defecto para claves primarias
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# === CONFIGURACIÓN DE CORREO (Gmail) ===
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'  # usa SMTP
EMAIL_HOST = 'smtp.gmail.com'        # servidor de Gmail
EMAIL_PORT = 587                     # puerto estándar con TLS
EMAIL_USE_TLS = True                 # cifrado
EMAIL_HOST_USER = config('EMAIL_HOST_USER')        # tu@gmail.com
EMAIL_HOST_PASSWORD = config('EMAIL_HOST_PASSWORD') # contraseña de app
DEFAULT_FROM_EMAIL = config('EMAIL_HOST_USER')     # remitente