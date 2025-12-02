from rest_framework import viewsets, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.db.models import Sum
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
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
    
    Requires JWT authentication.
    Returns only transactions belonging to the authenticated user.
    """
    
    serializer_class = TransactionSerializer
    
    def get_queryset(self):
        """
        Returns transactions for the authenticated user only.
        
        Optionally filters by:
        - description: partial, case-insensitive match
        - type: exact match ('income' or 'expense')
        """
        user = self.request.user
        queryset = Transaction.objects.filter(user=user)
        
        description = self.request.query_params.get('description', None)
        transaction_type = self.request.query_params.get('type', None)
        
        if description:
            queryset = queryset.filter(description__icontains=description)
        
        if transaction_type:
            queryset = queryset.filter(type=transaction_type)
        
        return queryset
    
    def perform_create(self, serializer):
        """
        Automatically assigns the authenticated user to new transactions.
        """
        serializer.save(user=self.request.user)


@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):
    """
    Login endpoint: POST /login/
    
    Accepts username and password, returns JWT access and refresh tokens.
    
    Request body:
    {
        "username": "user",
        "password": "password"
    }
    
    Response (success):
    {
        "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
        "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
    }
    """
    username = request.data.get('username')
    password = request.data.get('password')
    
    if not username or not password:
        return Response(
            {'error': 'Username and password are required.'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    user = authenticate(username=username, password=password)
    
    if user is None:
        return Response(
            {'error': 'Invalid credentials.'},
            status=status.HTTP_401_UNAUTHORIZED
        )
    
    refresh = RefreshToken.for_user(user)
    
    return Response({
        'access': str(refresh.access_token),
        'refresh': str(refresh),
    })


@api_view(['GET'])
def summary(request):
    """
    Custom endpoint: GET /summary/
    
    Returns aggregated financial data for the authenticated user:
    - total_income: sum of all income transactions
    - total_expense: sum of all expense transactions
    - net_balance: total_income - total_expense
    
    Requires JWT authentication.
    """
    user = request.user
    
    income_total = Transaction.objects.filter(user=user, type='income').aggregate(
        total=Sum('amount')
    )['total'] or 0
    
    expense_total = Transaction.objects.filter(user=user, type='expense').aggregate(
        total=Sum('amount')
    )['total'] or 0
    
    net_balance = income_total - expense_total
    
    return Response({
        'total_income': f"{income_total:.2f}",
        'total_expense': f"{expense_total:.2f}",
        'net_balance': f"{net_balance:.2f}"
    })
