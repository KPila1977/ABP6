# Autor: Carlos Pizarro Layana | Año: 2026 | Módulo 6 - Alkemy
"""
Enrutador principal del proyecto Alke Web Base.
Delega las rutas principales a la aplicación 'main'.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Delegación (include) hacia las rutas de la app principal
    path('', include('main.urls')),
]
