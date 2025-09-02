from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Pedido, ItemPedido
from produtos.models import Produto
from django.http import JsonResponse
from django.core.paginator import Paginator

@login_required
def adicionar_ao_carrinho(request, produto_id):
    produto = get_object_or_404(Produto, id=produto_id, status='disponivel')
    
    # Obter ou criar pedido pendente
    pedido, created = Pedido.objects.get_or_create(
        usuario=request.user, 
        status='pendente'
    )
    
    # Verificar se o item já existe no carrinho
    item, item_created = ItemPedido.objects.get_or_create(
        pedido=pedido,
        produto=produto,
        defaults={'quantidade': 1}
    )
    
    if not item_created:
        item.quantidade += 1
        item.save()
    
    messages.success(request, f'{produto.nome} adicionado ao carrinho!')
    return redirect('lista_produtos')


@login_required
def carrinho(request):
    pedido = Pedido.objects.filter(usuario=request.user, status='pendente').first()
    
    # Se não existe pedido ou pedido está vazio, redirecionar
    if not pedido or not pedido.itens.exists():
        if pedido and not pedido.itens.exists():
            pedido.delete()  # Remover pedido vazio
        messages.info(request, 'Seu carrinho está vazio.')
        return redirect('lista_produtos')
    
    return render(request, 'pedidos/carrinho.html', {'pedido': pedido})


@login_required
def remover_do_carrinho(request, item_id):
    item = get_object_or_404(ItemPedido, id=item_id, pedido__usuario=request.user)
    
    # Remover o item
    item.delete()
    
    # Verificar se o pedido ainda tem itens
    pedido = item.pedido
    if not pedido.itens.exists():
        # Se não tem mais itens, remover o pedido também
        pedido.delete()
        messages.info(request, 'Seu carrinho está vazio.')
        return redirect('lista_produtos')
    
    messages.success(request, 'Item removido do carrinho!')
    return redirect('carrinho')


@login_required
def atualizar_quantidade(request, item_id):
    if request.method == 'POST':
        item = get_object_or_404(ItemPedido, id=item_id, pedido__usuario=request.user)
        
        # Obter a mudança de quantidade do POST
        change = int(request.POST.get('quantidade', 0))
        
        if change != 0:
            nova_quantidade = item.quantidade + change
            
            if nova_quantidade > 0:
                item.quantidade = nova_quantidade
                item.save()
                
                return JsonResponse({
                    'success': True,
                    'subtotal': float(item.subtotal),
                    'total': float(item.pedido.total),
                    'quantidade': item.quantidade
                })
            else:
                # Se a quantidade for 0 ou negativa, remover o item
                item.delete()
                
                # Verificar se o pedido ainda tem itens
                if not item.pedido.itens.exists():
                    item.pedido.delete()
                    return JsonResponse({
                        'success': True,
                        'redirect': True,
                        'redirect_url': '/pedidos/carrinho/'
                    })
                
                return JsonResponse({
                    'success': True,
                    'removed': True,
                    'total': float(item.pedido.total)
                })
    
    return JsonResponse({'success': False, 'error': 'Requisição inválida'})


@login_required
def historico_pedidos(request):
    # Obter todos os pedidos do usuário (incluindo pendentes)
    pedidos = Pedido.objects.filter(usuario=request.user).order_by('-criado_em')
    
    # Filtro por status
    status_filter = request.GET.get('status', '')
    if status_filter:
        pedidos = pedidos.filter(status=status_filter)
    
    # Busca por ID do pedido
    query = request.GET.get('q', '')
    if query:
        try:
            pedido_id = int(query)
            pedidos = pedidos.filter(id=pedido_id)
        except ValueError:
            # Se não for um número, busca por itens do pedido
            pedidos = pedidos.filter(itens__produto__nome__icontains=query)
    
    # Paginação
    paginator = Paginator(pedidos, 10)  # 10 pedidos por página
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'pedidos/historico.html', {
        'page_obj': page_obj,
        'pedidos_count': pedidos.count(),
        'query': query,
        'status_filter': status_filter
    })

def carrinho_count(request):
    if request.user.is_authenticated:
        count = ItemPedido.objects.filter(
            pedido__usuario=request.user, 
            pedido__status='pendente'
        ).count()
    else:
        count = 0
    return {'carrinho_count': count}

@login_required
def cancelar_pedido(request, pedido_id):
    pedido = get_object_or_404(Pedido, id=pedido_id, usuario=request.user)
    
    if pedido.status == 'pendente':
        pedido.delete()
        messages.success(request, 'Pedido cancelado com sucesso!')
    else:
        messages.error(request, 'Não é possível cancelar pedidos já processados.')
    
    return redirect('historico_pedidos')