from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TransactionViewSet, summary, login

router = DefaultRouter()
router.register(r'transactions', TransactionViewSet, basename='transaction')

urlpatterns = [
    path('', include(router.urls)),
    path('summary/', summary, name='summary'),
    path('login/', login, name='login'),
]
