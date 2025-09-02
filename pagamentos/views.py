from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from pedidos.models import Pedido
from .models import Pagamento
from usuarios.models import Usuario

@login_required
def processar_pagamento(request):
    pedido = get_object_or_404(Pedido, usuario=request.user, status='pendente')
    
    if request.method == 'POST':
        if request.user.saldo >= pedido.total:
            # Processar pagamento
            request.user.saldo -= pedido.total
            request.user.save()
            
            # Atualizar status do pedido
            pedido.status = 'aprovado'
            pedido.save()
            
            # Registrar pagamento
            Pagamento.objects.create(pedido=pedido, valor=pedido.total)
            
            messages.success(request, 'Pagamento realizado com sucesso!')
            return redirect('lista_produtos')
        else:
            pedido.status = 'negado'
            pedido.save()
            messages.error(request, 'Saldo insuficiente para realizar o pagamento.')
            return redirect('carrinho')
    
    return render(request, 'pagamentos/processar_pagamento.html', {'pedido': pedido})