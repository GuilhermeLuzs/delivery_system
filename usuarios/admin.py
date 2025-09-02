from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Usuario

class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'tipo', 'saldo', 'criado_em')
    list_filter = ('tipo', 'is_staff', 'is_superuser')
    fieldsets = UserAdmin.fieldsets + (
        ('Informações Adicionais', {'fields': ('tipo', 'endereco', 'saldo')}),
    )

admin.site.register(Usuario, CustomUserAdmin)