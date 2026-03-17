from django.db import transaction
from django.contrib.auth.models import User
from .models import Balances, Transactions, Currencies
from decimal import Decimal

def perform_transfer(sender_id, receiver_id, currency_code, amount, description=""):
    """
    Realiza una transferencia entre dos usuarios en la moneda especificada.
    Garantiza la atomicidad utilizando transaction.atomic.
    """
    amount = Decimal(str(amount))
    if amount <= 0:
        raise ValueError("El monto debe ser positivo")

    with transaction.atomic():
        # Obtener la moneda
        try:
            currency = Currencies.objects.get(code=currency_code)
        except Currencies.DoesNotExist:
            raise ValueError(f"Moneda {currency_code} no encontrada")

        # Obtener emisor y receptor
        sender = User.objects.get(id=sender_id)
        receiver = User.objects.get(id=receiver_id)

        # Obtener o crear saldos
        sender_balance, _ = Balances.objects.get_or_create(
            user=sender, currency=currency, 
            defaults={'amount': Decimal('0.00')}
        )
        receiver_balance, _ = Balances.objects.get_or_create(
            user=receiver, currency=currency, 
            defaults={'amount': Decimal('0.00')}
        )

        # Verificar fondos
        if sender_balance.amount < amount:
            raise ValueError("Fondos insuficientes")

        # Actualizar saldos
        sender_balance.amount -= amount
        sender_balance.save()

        receiver_balance.amount += amount
        receiver_balance.save()

        # Crear registro de transacción
        Transactions.objects.create(
            sender=sender,
            receiver=receiver,
            currency=currency,
            amount=amount,
            type=Transactions.TRANSFER,
            description=description
        )

    return True

def get_user_summary(user_id):
    """
    Retorna un resumen de saldos y transacciones recientes para un usuario.
    """
    user = User.objects.get(id=user_id)
    balances = Balances.objects.filter(user=user)
    
    # Obtener todas las transacciones donde el usuario es emisor o receptor
    transactions = Transactions.objects.filter(
        models.Q(sender=user) | models.Q(receiver=user)
    ).order_by('-timestamp')[:10]
    
    return {
        'user': user,
        'balances': balances,
        'transactions': transactions
    }
