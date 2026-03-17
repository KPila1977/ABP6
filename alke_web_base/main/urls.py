# Autor: Carlos Pizarro Layana | Año: 2026 | Módulo 6 - Alkemy
"""
Enrutador de la aplicación 'main'.
Maneja las rutas específicas de esta sección del proyecto.
"""
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('productos/', views.productos, name='productos'),
    path('desarrolladores/', views.desarrolladores, name='desarrolladores'),
    path('compania/', views.compania, name='compania'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('registro/', views.registro, name='registro'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('transferir/', views.transferir, name='transferir'),
    path('historial/', views.historial, name='historial'),
]
