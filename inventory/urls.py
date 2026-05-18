from django.urls import path
from . import views

urlpatterns = [
    # Página inicial da App (Lista)
    path('', views.index, name='index'),
    
    # Página de Detalhe (ex: /equipamento/1/)
    path('equipamento/<int:pk>/', views.detalhe, name='detalhe'),
    
    # Página do Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),
]