# Autor: Carlos Pizarro Layana | Año: 2026 | Módulo 6 - Alkemy
from django.shortcuts import render, redirect
from django.contrib.auth import login as auth_login, authenticate, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.db import transaction
from django.db.models import Q
from decimal import Decimal
from .models import Balance, Transaction

def home(request):
    """Vista principal - Landing Page."""
    return render(request, 'index.html')

def productos(request):
    """Vista de productos."""
    return render(request, 'productos.html')

def desarrolladores(request):
    """Vista para desarrolladores y documentación API."""
    return render(request, 'desarrolladores.html')

def compania(request):
    """Vista de información de la compañía."""
    return render(request, 'compania.html')

def login_view(request):
    """Vista de inicio de sesión real integrada con auth."""
    if request.user.is_authenticated:
        return redirect('dashboard')
        
    if request.method == 'POST':
        u = request.POST.get('username')
        p = request.POST.get('password')
        user = authenticate(request, username=u, password=p)
        if user is not None:
            auth_login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Credenciales inválidas.')
            
    return render(request, 'login.html')

def logout_view(request):
    """Vista simple de cierre de sesión."""
    auth_logout(request)
    return redirect('home')

def registro(request):
    """Mockup de registro institucional."""
    return render(request, 'registro.html')

@login_required(login_url='login')
def dashboard(request):
    """Dashboard protegido que requiere inicio de sesión para los usuarios de prueba."""
    # Obtener el saldo real y las 3 últimas transacciones
    balance = request.user.balance.amount if hasattr(request.user, 'balance') else Decimal('0.00')
    recent_transactions = Transaction.objects.filter(
        Q(sender=request.user) | Q(receiver=request.user)
    ).order_by('-timestamp')[:3]
    
    # Calcular ingresos/egresos básicos del día para simular el panel (Opcional)
    context = {
        'user': request.user,
        'balance': balance,
        'recent_transactions': recent_transactions
    }
    return render(request, 'dashboard.html', context)

@login_required(login_url='login')
def transferir(request):
    """Vista para transferir fondos entre usuarios."""
    if request.method == 'POST':
        receiver_id = request.POST.get('receiver_id')
        amount_str = request.POST.get('amount')
        
        try:
            amount = Decimal(amount_str)
            if amount <= 0:
                messages.error(request, "El monto debe ser mayor a 0.")
                return redirect('transferir')
                
            with transaction.atomic():
                sender_balance = request.user.balance
                if sender_balance.amount < amount:
                    messages.error(request, "Fondos insuficientes.")
                    return redirect('transferir')
                    
                receiver = User.objects.get(id=receiver_id)
                receiver_balance = receiver.balance
                
                # Deduct and Add
                sender_balance.amount -= amount
                receiver_balance.amount += amount
                sender_balance.save()
                receiver_balance.save()
                
                # Record Transaction
                Transaction.objects.create(sender=request.user, receiver=receiver, amount=amount)
                
                messages.success(request, f"Transferencia de ${amount} a {receiver.first_name} realizada exitosamente.")
                return redirect('transferir')
                
        except User.DoesNotExist:
            messages.error(request, "El usuario destinatario no existe.")
        except Exception as e:
            messages.error(request, "Error procesando la transferencia. Verifique los datos.")
            
    users = User.objects.exclude(id=request.user.id)
    return render(request, 'transferir.html', {'users': users})

@login_required(login_url='login')
def historial(request):
    """Muestra todas las transacciones del usuario logueado."""
    transactions = Transaction.objects.filter(
        Q(sender=request.user) | Q(receiver=request.user)
    ).order_by('-timestamp')
    
    return render(request, 'historial.html', {'transactions': transactions})
