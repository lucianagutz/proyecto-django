# backend_auth/settings.py
import os
from pathlib import Path
from datetime import timedelta

BASE_DIR = Path(__file__).resolve().parent.parent

# 🚨 ¡IMPORTANTE! Cambia esta clave en producción
SECRET_KEY = 'tu-clave-secreta-de-django-aqui-cambiala' 

DEBUG = True

ALLOWED_HOSTS = ['127.0.0.1', 'localhost'] # Puedes añadir otros dominios

# ==================== CONFIGURACIÓN DE APPS ====================
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # Terceros (APIs)
    'rest_framework',
    'corsheaders',
    'rest_framework_simplejwt', 
    
    # Mis apps
    'core', 
]

# ==================== CONFIGURACIÓN DE MIDDLEWARE ====================
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'corsheaders.middleware.CorsMiddleware', # Esencial para React, debe ir primero
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'backend_auth.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'backend_auth.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = [
    # Puedes dejarlo por defecto
]

LANGUAGE_CODE = 'es-ar' 
TIME_ZONE = 'America/Argentina/Salta' # 🚨 Ajusta tu zona horaria

USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# ==================== CONFIGURACIÓN DE CORS ====================
# Permite a cualquier origen (incluyendo React en otro puerto) acceder a la API.
CORS_ALLOW_ALL_ORIGINS = True 

# ==================== CONFIGURACIÓN DE DRF Y JWT ====================
REST_FRAMEWORK = {
    # Usamos JWT como método de autenticación por defecto
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    )
}

SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(minutes=10), # Validez corta
    "REFRESH_TOKEN_LIFETIME": timedelta(days=1),    # Validez larga
    "ROTATE_REFRESH_TOKENS": True,
}