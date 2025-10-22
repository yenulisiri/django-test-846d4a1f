from django.urls import path
from . import views

urlpatterns = [
    path('calculate/', views.CalculatorAPIView.as_view(), name='calculate'),
    path('calculations/', views.CalculatorAPIView.as_view(), name='calculations'),
    path('calculations/<int:pk>/', views.CalculationDetailAPIView.as_view(), name='calculation_detail'),
    path('clear/', views.ClearCalculationsAPIView.as_view(), name='clear_calculations'),
]