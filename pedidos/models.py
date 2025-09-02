from django.db import models
from usuarios.models import Usuario
from produtos.models import Produto

class Pedido(models.Model):
    STATUS_CHOICES = (
        ('pendente', 'Pendente'),
        ('negado', 'Negado'),
        ('aprovado', 'Aprovado'),
    )
    
    status = models.CharField(max_length=8, choices=STATUS_CHOICES, default='pendente')
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    criado_em = models.DateTimeField(auto_now_add=True)
    
    @property
    def total(self):
        return sum(item.subtotal for item in self.itens.all())
    
    def __str__(self):
        return f"Pedido #{self.id} - {self.usuario.username}"

class ItemPedido(models.Model):
    pedido = models.ForeignKey(Pedido, related_name='itens', on_delete=models.CASCADE)
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE)
    quantidade = models.PositiveIntegerField()
    
    @property
    def subtotal(self):
        return self.produto.preco * self.quantidade
    
    def __str__(self):
        return f"{self.quantidade}x {self.produto.nome}"