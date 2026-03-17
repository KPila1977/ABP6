# Autor: Carlos Pizarro Layana | Año: 2026 | Módulo 6 - Alkemy
from django.contrib import admin
from .models import Balance, Transaction

@admin.register(Balance)
class BalanceAdmin(admin.ModelAdmin):
    list_display = ('user', 'amount')

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('sender', 'receiver', 'amount', 'timestamp')
