from django.shortcuts import render, get_object_or_404
from .models import Equipamento

# Página 1: Lista total de inventário
def index(request):
    equipamentos = Equipamento.objects.all()
    return render(request, 'inventory/index.html', {'equipamentos': equipamentos})

# Página 2: Detalhes de um equipamento específico
def detalhe(request, pk):
    item = get_object_or_404(Equipamento, pk=pk)
    return render(request, 'inventory/detalhe.html', {'item': item})

# Página 3: Dashboard de Estados (Estatísticas simples)
def dashboard(request):
    total = Equipamento.objects.count()
    online = Equipamento.objects.filter(estado='Online').count()
    offline = Equipamento.objects.filter(estado='Offline').count()
    return render(request, 'inventory/dashboard.html', {
        'total': total, 'online': online, 'offline': offline
    })