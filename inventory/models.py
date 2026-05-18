from django.db import models

class Equipamento(models.Model):
    # As opções para o estado do equipamento
    ESTADO_CHOICES = [
        ('Online', 'Online'),
        ('Offline', 'Offline'),
        ('Manutencao', 'Em Manutenção'),
    ]

    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    estado = models.CharField(
        max_length=20, 
        choices=ESTADO_CHOICES, 
        default='Online'
    )
    data_registo = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nome} ({self.estado})"