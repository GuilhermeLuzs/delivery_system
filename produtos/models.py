from django.db import models

class Produto(models.Model):
    STATUS_CHOICES = (
        ('disponivel', 'Disponível'),
        ('indisponivel', 'Indisponível'),
    )
    
    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    img = models.ImageField(upload_to='produtos/')
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default='disponivel')
    
    def __str__(self):
        return self.nome