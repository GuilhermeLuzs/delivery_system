from django.urls import path
from . import views

urlpatterns = [
    # Rotas de autenticação
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.registro, name='register'),
    
    # Rotas de perfil e outras rotas personalizadas
    path('perfil/', views.perfil, name='perfil'),
    path('perfil/alterar-senha/', views.alterar_senha, name='alterar_senha'),
    path('detalhes-cliente/<int:cliente_id>/', views.detalhes_cliente, name='detalhes_cliente'),
    path('clientes/', views.gerenciar_clientes, name='gerenciar_clientes'),
    path('clientes/buscar/', views.buscar_clientes, name='buscar_clientes'),
]