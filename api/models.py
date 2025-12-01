from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal

class Transaction(models.Model):
    INCOME = 'income'
    EXPENSE = 'expense'
    
    TRANSACTION_TYPES = [
        (INCOME, 'Income'),
        (EXPENSE, 'Expense')
    ]

    description = models.CharField(max_length=255)
    amount = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))]
    )
    type = models.CharField(max_length=7, choices=TRANSACTION_TYPES)
    date = models.DateField()

    def __str__(self):
        return f"{self.get_type_display()} of {self.amount} on {self.date}: {self.description}"
