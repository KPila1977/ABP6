# Alke Wallet 2026

Billetera digital interactiva desarrollada con Django 5, enfocada en la seguridad, la experiencia de usuario y la integridad de los datos.

## 🚀 Características Finales
- **Autenticación Centralizada**: Sistema de inicio de sesión seguro utilizando `django.contrib.auth`.
- **Protección Ant-IDOR**: Eliminación de dependencias de ID en las URLs para prevenir acceso no autorizado a datos de otros usuarios.e
- **Arquitectura de Datos Robusta**: Base de datos SQLite normalizada con transacciones atómicas.e
- **Interfaz Premium**: Diseño moderno corporativo con componentes limpios y animaciones suaves.

## �️ Instalación y Ejecución

1. **Clonar el repositorio** (si aplica):
   ```bash
   cd /home/kpl/Desktop/Python/ABP6b
   ```

2. **Instalar dependencias**:
   ```bash
   pip install django
   ```

3. **Preparar la Base de Datos**:
   ```bash
   python3 manage.py migrate
   ```

4. **Crear Usuarios de Prueba** (Opcional si ya se ejecutó):
   ```bash
   python3 migrate_users.py
   ```

5. **Iniciar el Servidor**:
   ```bash
   python3 manage.py runserver 8001
   ```

## 🔐 Datos de Acceso para Pruebas

Para probar las funcionalidades de transferencia e historial, puedes usar los siguientes usuarios preconfigurados:

| Usuario | Contraseña | Rol |
| :--- | :--- | :--- |
| **carlos** | `123456` | Administrador / Usuario Principal |
| **ana** | `123456` | Usuario Destinatario |
| **bob** | `123456` | Usuario de Pruebas |

## 🧪 Casos de Prueba Recomendados

1. **Seguridad de Acceso**: Intenta entrar a `http://127.0.0.1:8001/dashboard/` sin estar logueado. El sistema debe redirigirte al login.
2. **Transferencia Exitosa**: Loguéate como `carlos`, ve a "Enviar", selecciona a `Ana Maria`, ingresa un monto (ej: `500`) y confirma. Verifica la reducción del saldo y el mensaje de éxito.
3. **Historial de Transacciones**: Revisa la sección de historial para ver el registro detallado de la transferencia realizada.
4. **Protección IDOR**: Observa que no hay identificadores de usuario en la barra de direcciones, lo que impide que un usuario intente ver el dashboard de otro cambiando un número.

---
**Autor:** Carlos Pizarro Layana  
**Año:** 2026  
*Desarrollado como parte del proyecto ABP Alke Wallet.*
