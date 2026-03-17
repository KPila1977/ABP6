from django.utils.deprecation import MiddlewareMixin
from django.contrib.auth import logout
from django.shortcuts import redirect
from django.conf import settings
from django.contrib import messages
import time

class AutoLogoutMiddleware(MiddlewareMixin):
    def process_request(self, request):
        if not request.user.is_authenticated:
            return

        current_time = time.time()
        # Verificar última actividad
        last_activity = request.session.get('last_touch', current_time)
        
        # Calcular si ha pasado el tiempo límite (60 segundos)
        time_elapsed = current_time - last_activity
        
        if time_elapsed > getattr(settings, 'SESSION_COOKIE_AGE', 60):
            # Expiró el tiempo, forzamos cierre brutal de sesión
            logout(request)
            request.session.flush()
            messages.info(request, "Tu sesión expiró por motivos de seguridad.")
            return redirect('login') # Fuerza recarga visual a login
        else:
            # Sigue activo, renovamos el temporizador interno
            request.session['last_touch'] = current_time
