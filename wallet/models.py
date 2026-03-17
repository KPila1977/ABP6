from django.db import models
from django.contrib.auth.models import User

class Currencies(models.Model):
    code = models.CharField(unique=True, max_length=10)
    name = models.CharField(max_length=100)
    symbol = models.CharField(max_length=10)

    class Meta:
        managed = True
        db_table = 'currencies'
    
    def __str__(self):
        return self.code

# El modelo Users personalizado se elimina a favor del modelo User estándar de Django

class Balances(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    currency = models.ForeignKey(Currencies, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=18, decimal_places=2)
    last_updated = models.DateTimeField(auto_now=True, blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'balances'
        unique_together = (('user', 'currency'),)

class Transactions(models.Model):
    TRANSFER = 'TRANSFER'
    DEPOSIT = 'DEPOSIT'
    WITHDRAWAL = 'WITHDRAWAL'
    TYPE_CHOICES = [
        (TRANSFER, 'Transferencia'),
        (DEPOSIT, 'Depósito'),
        (WITHDRAWAL, 'Retiro'),
    ]

    sender = models.ForeignKey(User, on_delete=models.SET_NULL, blank=True, null=True, related_name='sent_transactions')
    receiver = models.ForeignKey(User, on_delete=models.SET_NULL, blank=True, null=True, related_name='received_transactions')
    currency = models.ForeignKey(Currencies, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=18, decimal_places=2)
    type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    timestamp = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    description = models.TextField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'transactions'

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    
    CLASS_CHOICES = [
        ('STANDARD', 'Estándar'),
        ('PREMIUM', 'Premium'),
        ('BUSINESS', 'Negocios'),
    ]
    user_class = models.CharField(max_length=20, choices=CLASS_CHOICES, default='STANDARD')

    class Meta:
        managed = True
        db_table = 'user_profiles'

    def __str__(self):
        return f"{self.user.username} - {self.user_class}"

class Contact(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='contacts')
    contact_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='added_by')
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        managed = True
        db_table = 'contacts'
        unique_together = (('user', 'contact_user'),)

    def __str__(self):
        return f"{self.user.username} -> {self.contact_user.username}"
