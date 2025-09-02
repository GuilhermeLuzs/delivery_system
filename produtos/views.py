from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .models import Produto
from .forms import ProdutoForm

from django.core.paginator import Paginator
from django.utils import timezone
from datetime import timedelta
from django.db.models import Sum, Count, F
from usuarios.models import Usuario
from pedidos.models import Pedido, ItemPedido
from pagamentos.models import Pagamento

def lista_produtos(request):
    produtos = Produto.objects.filter(status='disponivel')
    return render(request, 'produtos/lista_produtos.html', {'produtos': produtos})

def is_administrador(user):
    return user.tipo == 'administrador'

@login_required
@user_passes_test(is_administrador)
def gerenciar_produtos(request):
    # Obter todos os produtos
    produtos = Produto.objects.all().order_by('nome')
    
    # Filtro por status
    status_filter = request.GET.get('status', '')
    if status_filter:
        produtos = produtos.filter(status=status_filter)
    
    # Busca por nome
    query = request.GET.get('q', '')
    if query:
        produtos = produtos.filter(nome__icontains=query)
    
    # Paginação
    paginator = Paginator(produtos, 5)  # 5 produtos por página
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'produtos/gerenciar_produtos.html', {
        'page_obj': page_obj,
        'produtos_count': produtos.count(),
        'query': query,
        'status_filter': status_filter
    })

@login_required
@user_passes_test(is_administrador)
def buscar_produtos(request):
    query = request.GET.get('q', '')
    status_filter = request.GET.get('status', '')
    
    produtos = Produto.objects.all()
    
    if query:
        produtos = produtos.filter(nome__icontains=query)
    
    if status_filter:
        produtos = produtos.filter(status=status_filter)
    
    produtos = produtos.order_by('nome')
    
    # Paginação
    paginator = Paginator(produtos, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'produtos/gerenciar_produtos.html', {
        'page_obj': page_obj,
        'produtos_count': produtos.count(),
        'query': query,
        'status_filter': status_filter
    })

@login_required
@user_passes_test(is_administrador)
def cadastrar_produto(request):
    if request.method == 'POST':
        form = ProdutoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Produto cadastrado com sucesso!')
            return redirect('gerenciar_produtos')
    else:
        form = ProdutoForm()
    return render(request, 'produtos/cadastrar_produto.html', {'form': form})

@login_required
@user_passes_test(is_administrador)
def editar_produto(request, produto_id):
    produto = get_object_or_404(Produto, id=produto_id)
    if request.method == 'POST':
        form = ProdutoForm(request.POST, request.FILES, instance=produto)
        if form.is_valid():
            form.save()
            messages.success(request, 'Produto atualizado com sucesso!')
            return redirect('gerenciar_produtos')
    else:
        form = ProdutoForm(instance=produto)
    return render(request, 'produtos/editar_produto.html', {'form': form, 'produto': produto})

@login_required
@user_passes_test(is_administrador)
def excluir_produto(request, produto_id):
    produto = get_object_or_404(Produto, id=produto_id)
    produto.delete()
    messages.success(request, 'Produto excluído com sucesso!')
    return redirect('gerenciar_produtos')

