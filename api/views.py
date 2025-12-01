from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db.models import Sum
from .models import Transaction
from .serializers import TransactionSerializer

class TransactionViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Transaction CRUD operations.
    
    Provides:
    - list: GET /transactions/ (with optional filters)
    - create: POST /transactions/
    - retrieve: GET /transactions/:id/
    - update: PUT /transactions/:id/
    - partial_update: PATCH /transactions/:id/
    - destroy: DELETE /transactions/:id/
    """
    
    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializer
    
    def get_queryset(self):
        """
        Optionally filters transactions by description and type.
        
        Query parameters:
        - description: partial, case-insensitive match
        - type: exact match ('income' or 'expense')
        """
        queryset = Transaction.objects.all()
        
        description = self.request.query_params.get('description', None)
        transaction_type = self.request.query_params.get('type', None)
        
        if description:
            queryset = queryset.filter(description__icontains=description)
        
        if transaction_type:
            queryset = queryset.filter(type=transaction_type)
        
        return queryset


@api_view(['GET'])
def summary(request):
    """
    Custom endpoint: GET /summary/
    
    Returns aggregated financial data:
    - total_income: sum of all income transactions
    - total_expense: sum of all expense transactions
    - net_balance: total_income - total_expense
    """
    income_total = Transaction.objects.filter(type='income').aggregate(
        total=Sum('amount')
    )['total'] or 0
    
    expense_total = Transaction.objects.filter(type='expense').aggregate(
        total=Sum('amount')
    )['total'] or 0
    
    net_balance = income_total - expense_total
    
    return Response({
        'total_income': f"{income_total:.2f}",
        'total_expense': f"{expense_total:.2f}",
        'net_balance': f"{net_balance:.2f}"
    })
