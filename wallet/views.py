from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Balances, Transactions, Currencies, UserProfile, Contact
from .services import perform_transfer
from django.db.models import Q

@login_required
@never_cache
def dashboard(request):
    """
    Vista principal del panel de control para el usuario autenticado.
    """
    user = request.user
    balances = Balances.objects.filter(user=user)
    recent_transactions = Transactions.objects.filter(
        Q(sender=user) | Q(receiver=user)
    ).order_by('-timestamp')[:5]

    context = {
        'user': user,
        'balances': balances,
        'recent_transactions': recent_transactions,
    }
    return render(request, 'wallet/dashboard.html', context)

@login_required
@never_cache
def transaction_history(request):
    """
    Vista del historial completo de transacciones del usuario actual.
    """
    user = request.user
    transactions = Transactions.objects.filter(
        Q(sender=user) | Q(receiver=user)
    ).order_by('-timestamp')

    return render(request, 'wallet/history.html', {'transactions': transactions, 'user': user})

@login_required
@never_cache
def send_money(request):
    """
    Vista de envío de dinero con procesamiento de formulario.
    """
    user = request.user
    if request.method == 'POST':
        receiver_id = request.POST.get('receiver_id')
        currency_code = request.POST.get('currency_code')
        amount = request.POST.get('amount')
        description = request.POST.get('description', '')

        try:
            perform_transfer(user.id, receiver_id, currency_code, amount, description)
            messages.success(request, f'¡Se enviaron correctamente {amount} {currency_code}!')
            return redirect('dashboard')
        except Exception as e:
            messages.error(request, f'Error: {str(e)}')

    # Obtener SOLO los destinatarios en la agenda del usuario
    contact_ids = Contact.objects.filter(user=user).values_list('contact_user_id', flat=True)
    recipients = User.objects.filter(id__in=contact_ids)
    
    currencies = Currencies.objects.all()
    balances = Balances.objects.filter(user=user)

    context = {
        'user': user,
        'recipients': recipients,
        'currencies': currencies,
        'balances': balances,
    }
    return render(request, 'wallet/send_money.html', context)

@login_required
@never_cache
def profile_view(request):
    """
    Vista del perfil de usuario y agenda de contactos
    """
    user = request.user
    profile, created = UserProfile.objects.get_or_create(user=user)
    contacts = Contact.objects.filter(user=user)
    
    context = {
        'user': user,
        'profile': profile,
        'contacts': contacts,
    }
    return render(request, 'wallet/profile.html', context)

from django.contrib.auth import authenticate

@login_required
@never_cache
def add_contact(request):
    """
    Vista para agregar un nuevo contacto con re-autenticación de seguridad
    """
    if request.method == 'POST':
        contact_username = request.POST.get('contact_username')
        password_verify = request.POST.get('password_verify')
        
        # Validar credenciales de seguridad
        user = authenticate(request, username=request.user.username, password=password_verify)
        if user is None:
            messages.error(request, 'Contraseña incorrecta. Verificación de seguridad fallida.')
            return redirect('add_contact')
            
        try:
            # Buscar al usuario a agregar
            contact_user = User.objects.get(username=contact_username)
            if contact_user == request.user:
                messages.error(request, 'No puedes agregarte a ti mismo como contacto.')
            else:
                Contact.objects.get_or_create(user=request.user, contact_user=contact_user)
                messages.success(request, f'¡{contact_username} ha sido añadido a tu agenda segura!')
                return redirect('profile')
        except User.DoesNotExist:
            messages.error(request, 'El usuario ingresado no existe en Alke-UPI.')
            
    return render(request, 'wallet/add_contact.html')

from django.contrib.auth.forms import UserCreationForm, PasswordChangeForm
from django.contrib.auth import login, update_session_auth_hash

def register(request):
    """
    Vista para registrar nuevos usuarios en el sistema.
    """
    if request.user.is_authenticated:
        return redirect('dashboard')
        
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Crear perfil automáticamente
            UserProfile.objects.create(user=user)
            # Autenticar al usuario tras el registro exitoso
            login(request, user)
            messages.success(request, f'¡Bienvenido {user.username}! Tu cuenta ha sido creada exitosamente.')
            return redirect('dashboard')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{error}")
    else:
        form = UserCreationForm()
        
    return render(request, 'wallet/register.html', {'form': form})

@login_required
@never_cache
def change_password(request):
    """
    Vista personalizada para el ciclo de cambio de contraseña incluyendo mensajes de éxito.
    """
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            # update_session_auth_hash evita que el usuario se desloguee tras cambiar su clave
            update_session_auth_hash(request, user)
            messages.success(request, '¡Tu contraseña ha sido actualizada con éxito y la sesión fue asegurada!')
            return redirect('profile')
        else:
            messages.error(request, 'La nueva contraseña fue rechazada. Corrige los requisitos listados abajo.')
    else:
        form = PasswordChangeForm(request.user)
    return render(request, 'wallet/password_change.html', {'form': form})
