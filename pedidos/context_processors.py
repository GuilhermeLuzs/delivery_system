# # Crie este arquivo
from .models import ItemPedido, Pedido

def carrinho_count(request):
    if request.user.is_authenticated:
        # Buscar pedido pendente do usuário
        pedido = Pedido.objects.filter(
            usuario=request.user, 
            status='pendente'
        ).first()
        
        if pedido:
            count = pedido.itens.count()
        else:
            count = 0
    else:
        count = 0
    return {'carrinho_count': count}