from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.forms import PasswordChangeForm, AuthenticationForm
from django.contrib import messages
from .models import Usuario
from pagamentos.models import Pagamento
from .forms import RegistroForm, PerfilForm
from django.core.paginator import Paginator

def login_view(request):
    """
    Função de login que lida com o AuthenticationForm do Django.
    """
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Bem-vindo, {user.username}!')
            return redirect('lista_produtos')
        else:
            messages.error(request, 'Usuário ou senha inválidos. Por favor, tente novamente.')
    else:
        form = AuthenticationForm()
    return render(request, 'registration/login.html', {'form': form})

def logout_view(request):
    """
    Handles user logout.
    """
    logout(request)
    messages.info(request, 'Você foi desconectado com sucesso.')
    return redirect('login')

def registro(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Cadastro realizado com sucesso!')
            return redirect('lista_produtos')
        else:
            messages.error(request, 'Erro ao cadastrar. Verifique os dados fornecidos.')
    else:
        form = RegistroForm()
    return render(request, 'registration/register.html', {'form': form})

@login_required
def perfil(request):
    if request.method == 'POST':
        form = PerfilForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Perfil atualizado com sucesso!')
            return redirect('perfil')
    else:
        form = PerfilForm(instance=request.user)
    return render(request, 'usuarios/perfil.html', {'form': form})

@login_required
def alterar_senha(request):
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, 'Senha alterada com sucesso!')
            return redirect('perfil')
    else:
        form = PasswordChangeForm(request.user)
    return render(request, 'usuarios/alterar_senha.html', {'form': form})

def is_administrador(user):
    return user.tipo == 'administrador'

@login_required
@user_passes_test(is_administrador)
def detalhes_cliente(request, cliente_id):
    cliente = get_object_or_404(Usuario, id=cliente_id, tipo='cliente')
    pagamentos = Pagamento.objects.filter(pedido__usuario=cliente)
    return render(request, 'usuarios/detalhes_cliente.html', {
        'cliente': cliente,
        'pagamentos': pagamentos
    })




@login_required
@user_passes_test(lambda u: u.tipo == 'administrador')
def gerenciar_clientes(request):
    # Obter todos os usuários do tipo cliente
    clientes = Usuario.objects.filter(tipo='cliente').order_by('-date_joined')
    
    # Paginação
    paginator = Paginator(clientes, 5)  # 5 clientes por página
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'usuarios/gerenciar_clientes.html', {
        'page_obj': page_obj,
        'clientes_count': clientes.count()
    })

@login_required
@user_passes_test(lambda u: u.tipo == 'administrador')
def buscar_clientes(request):
    query = request.GET.get('q', '')
    
    if query:
        clientes = Usuario.objects.filter(
            tipo='cliente'
        ).filter(
            username__icontains=query
        ) | Usuario.objects.filter(
            tipo='cliente'
        ).filter(
            email__icontains=query
        )
    else:
        clientes = Usuario.objects.filter(tipo='cliente')
    
    clientes = clientes.order_by('-date_joined')
    
    return render(request, 'usuarios/gerenciar_clientes.html', {
        'page_obj': clientes,
        'clientes_count': clientes.count(),
        'query': query
    })