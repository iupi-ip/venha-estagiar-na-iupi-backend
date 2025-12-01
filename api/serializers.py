from rest_framework import serializers
from .models import Transaction

class TransactionSerializer(serializers.ModelSerializer):
    """
    Serializer for Transaction model.
    """
    
    class Meta:
        model = Transaction
        fields = '__all__'
    
    def validate_amount(self, value):
        """
        Validates that amount is greater than zero.
        """
        if value <= 0:
            raise serializers.ValidationError("Amount must be greater than zero.")
        return value
    
    def validate_type(self, value):
        """
        Validates that type is either 'income' or 'expense'.
        """
        if value not in ['income', 'expense']:
            raise serializers.ValidationError("Type must be 'income' or 'expense'.")
        return value
