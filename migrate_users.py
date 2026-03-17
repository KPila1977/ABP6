import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'alke_wallet.settings')
django.setup()

from django.contrib.auth.models import User
from wallet.models import Balances, Currencies

def migrate_users():
    users_data = [
        {'username': 'carlos', 'email': 'carlos@example.com', 'first_name': 'Carlos', 'last_name': 'Pizarro'},
        {'username': 'ana', 'email': 'ana@example.com', 'first_name': 'Ana', 'last_name': 'Maria'},
        {'username': 'bob', 'email': 'bob@example.com', 'first_name': 'Bob', 'last_name': 'Builder'},
    ]

    for data in users_data:
        user, created = User.objects.get_or_create(username=data['username'], defaults={
            'email': data['email'],
            'first_name': data['first_name'],
            'last_name': data['last_name'],
            'is_staff': True,
            'is_superuser': True if data['username'] == 'carlos' else False
        })
        if created or not user.has_usable_password():
            user.set_password('123456')
            user.save()
            print(f"Usuario {data['username']} creado/actualizado con éxito.")
        else:
            print(f"Usuario {data['username']} ya existe.")

if __name__ == '__main__':
    migrate_users()
