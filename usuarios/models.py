from django.contrib.auth.models import AbstractUser, Group, Permission
from django.db import models

class Usuario(AbstractUser):
    # Campos que já existiam
    TIPOS_USUARIO = (
        ('cliente', 'Cliente'),
        ('administrador', 'Administrador'),
    )
    
    tipo = models.CharField(max_length=13, choices=TIPOS_USUARIO, default='cliente')
    endereco = models.TextField()
    saldo = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    criado_em = models.DateTimeField(auto_now_add=True)
    
    # Adicionando os campos para resolver o conflito de related_name
    groups = models.ManyToManyField(
        Group,
        related_name='custom_user_groups',
        blank=True,
        help_text='The groups this user belongs to. A user will get all permissions granted to each of their groups.',
    )
    user_permissions = models.ManyToManyField(
        Permission,
        related_name='custom_user_permissions',
        blank=True,
        help_text='Specific permissions for this user.',
    )

    def __str__(self):
        return self.username