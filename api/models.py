from django.db import models
from django.core.validators import MinValueValidator
from django.contrib.auth.models import User
from decimal import Decimal

class Transaction(models.Model):
    """
    Represents a financial transaction (income or expense).
    
    Fields:
        user: User who owns this transaction
        description: Description of the transaction
        amount: Transaction value (must be positive)
        type: Transaction type ('income' or 'expense')
        date: Transaction date in YYYY-MM-DD format
    """
    
    INCOME = 'income'
    EXPENSE = 'expense'
    
    TRANSACTION_TYPES = [
        (INCOME, 'Income'),
        (EXPENSE, 'Expense')
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='transactions', null=True, blank=True)
    description = models.CharField(max_length=255)
    amount = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))]
    )
    type = models.CharField(max_length=7, choices=TRANSACTION_TYPES)
    date = models.DateField()

    def __str__(self):
        return f"{self.user.username} - {self.get_type_display()} of {self.amount} on {self.date}: {self.description}"
