# Autor: Carlos Pizarro Layana | Año: 2026 | Módulo 6 - Alkemy
import os
import django

# Configurar el entorno de Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'alke_web_base.settings')
django.setup()

from django.contrib.auth.models import User
from main.models import Balance

def create_demo_users():
    """Crea 3 usuarios de demostración para el entorno de pruebas con saldos iniciales."""
    users_data = [
        {'username': 'carlos', 'email': 'carlos@alke.com', 'password': 'password123', 'first_name': 'Carlos', 'last_name': 'Pizarro', 'balance': 24500.00},
        {'username': 'ana', 'email': 'ana@alke.com', 'password': 'password123', 'first_name': 'Ana', 'last_name': 'García', 'balance': 5000.00},
        {'username': 'bob', 'email': 'bob@alke.com', 'password': 'password123', 'first_name': 'Bob', 'last_name': 'Builder', 'balance': 1000.00},
    ]

    print("--- Generando Usuarios de Prueba Alke Web Base ---")
    for data in users_data:
        # Verificar si el usuario ya existe para no duplicarlo
        if not User.objects.filter(username=data['username']).exists():
            user = User.objects.create_user(
                username=data['username'],
                email=data['email'],
                password=data['password'],
                first_name=data['first_name'],
                last_name=data['last_name']
            )
            print(f"✅ Usuario creado exitosamente: {user.username} (Email: {user.email})")
        else:
            user = User.objects.get(username=data['username'])
            print(f"⚠️ El usuario '{data['username']}' ya existe.")
            
        # Asignar o actualizar el saldo
        balance, created = Balance.objects.get_or_create(user=user)
        balance.amount = data['balance']
        balance.save()
        print(f"   💸 Saldo de ${balance.amount} asignado a {user.username}.")
    
    print("\nProceso de carga de usuarios finalizado.")

if __name__ == '__main__':
    create_demo_users()
