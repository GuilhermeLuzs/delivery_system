import os
import django
from decimal import Decimal

# Configura o ambiente Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

# Importa os modelos
from usuarios.models import Usuario
from produtos.models import Produto
from pedidos.models import Pedido, ItemPedido
from pagamentos.models import Pagamento


def create_sample_data():
    """
    Função principal para criar dados de exemplo no banco de dados.
    """
    print("Iniciando a criação de dados de exemplo...")
    
    # 1. Criar administrador padrão se não existir (mantendo sua lógica original)
    if not Usuario.objects.filter(username='admin').exists():
        Usuario.objects.create_superuser(
            username='admin',
            email='admin@delivery.com',
            password='admin123',
            tipo='administrador',
            endereco='Endereço do administrador'
        )
        print("Administrador criado: username=admin, password=admin123")
    else:
        print("Administrador já existe. Pulando a criação.")

    # 2. Criar um cliente de exemplo
    cliente, created = Usuario.objects.get_or_create(
        username='johndoe',
        email='johndoe@example.com',
        defaults={
            'tipo': 'cliente',
            'endereco': 'Rua Exemplo, 123',
            'password': 'cliente123',
        }
    )
    if created:
        print(f"Cliente criado: {cliente.username}")
        cliente.set_password('cliente123')
        cliente.save()
    else:
        print(f"Cliente já existe: {cliente.username}. Pulando a criação.")

    # 3. Criar produtos de exemplo
    produto1, created = Produto.objects.get_or_create(
        nome='Hambúrguer Clássico',
        defaults={
            'descricao': 'Um delicioso hambúrguer de carne com queijo, alface e tomate.',
            'preco': Decimal('25.50'),
            'img': 'produtos/hamburguer.png',
            'status': 'disponivel',
        }
    )
    if created:
        print(f"Produto criado: {produto1.nome}")

    produto2, created = Produto.objects.get_or_create(
        nome='Batata Frita',
        defaults={
            'descricao': 'Porção grande de batatas fritas crocantes e sequinhas.',
            'preco': Decimal('12.00'),
            'img': 'produtos/batata.png',
            'status': 'disponivel',
        }
    )
    if created:
        print(f"Produto criado: {produto2.nome}")

    # 4. Criar um pedido para o cliente de exemplo
    pedido, created = Pedido.objects.get_or_create(
        usuario=cliente,
        defaults={
            'status': 'pendente',
        }
    )
    if created:
        print(f"Pedido criado para o cliente {cliente.username}")
    else:
        print(f"Pedido já existe para o cliente {cliente.username}. Pulando a criação.")

    # 5. Adicionar itens ao pedido
    item1, created = ItemPedido.objects.get_or_create(
        pedido=pedido,
        produto=produto1,
        defaults={'quantidade': 2}
    )
    if created:
        print(f"Item de pedido adicionado: {item1.quantidade}x {item1.produto.nome}")

    item2, created = ItemPedido.objects.get_or_create(
        pedido=pedido,
        produto=produto2,
        defaults={'quantidade': 1}
    )
    if created:
        print(f"Item de pedido adicionado: {item2.quantidade}x {item2.produto.nome}")

    # 6. Criar um pagamento para o pedido
    pagamento, created = Pagamento.objects.get_or_create(
        pedido=pedido,
        defaults={'valor': pedido.total}
    )
    if created:
        print(f"Pagamento de R${pagamento.valor} criado para o pedido #{pedido.id}")
    
    print("\nPreenchimento do banco de dados concluído com sucesso!")


if __name__ == '__main__':
    create_sample_data()