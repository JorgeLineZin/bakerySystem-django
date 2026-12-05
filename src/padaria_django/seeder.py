import os
import sys
from datetime import timedelta
from decimal import Decimal
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = BASE_DIR.parent.parent
MOCK_ASSETS_DIR = PROJECT_ROOT / "docs" / "assets" / "mockAssets"

sys.path.insert(0, str(BASE_DIR))
sys.path.insert(0, str(BASE_DIR / "apps"))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

import django

django.setup()

from catalogo.models import Categoria, Fornada, Produto
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from django.core.files import File
from django.db import transaction
from django.utils import timezone
from pedidos.models import AvaliacaoPedido, ItemPedido, Pedido
from usuarios.models import Endereco, Usuario


def criar_grupo_operacional():
    grupo, _ = Group.objects.get_or_create(name="Equipe Operacional")
    modelos_permitidos = [Fornada, Produto, Pedido]
    permissoes = []
    for modelo in modelos_permitidos:
        ct = ContentType.objects.get_for_model(modelo)
        perms = Permission.objects.filter(
            content_type=ct,
            codename__in=[
                f"view_{modelo._meta.model_name}",
                f"change_{modelo._meta.model_name}",
                f"add_{modelo._meta.model_name}",
            ],
        )
        permissoes.extend(perms)
    grupo.permissions.set(permissoes)
    return grupo


def criar_usuarios(grupo_operacional):
    # 1. Diretora / Administradora Geral
    diretora, criada = Usuario.objects.get_or_create(
        username="maria",
        defaults={
            "first_name": "Maria",
            "last_name": "Diretora",
            "email": "maria@fornadacerta.com.br",
            "telefone": "(61) 99999-0001",
            "is_staff": True,
            "is_superuser": True,
        },
    )
    if criada:
        diretora.set_password("admin123")
        diretora.save()

    # 2. Funcionário de Balcão / Produção (acesso restrito)
    balcao, criado = Usuario.objects.get_or_create(
        username="balcao",
        defaults={
            "first_name": "Carlos",
            "last_name": "Atendimento",
            "email": "balcao@fornadacerta.com.br",
            "telefone": "(61) 99999-0002",
            "is_staff": True,
            "is_superuser": False,
        },
    )
    if criado:
        balcao.set_password("balcao123")
        balcao.save()
    balcao.groups.add(grupo_operacional)

    # 3. Clientes de Exemplo
    cliente1, c1_criado = Usuario.objects.get_or_create(
        username="joao_silva",
        defaults={
            "first_name": "João",
            "last_name": "Silva",
            "email": "joao@email.com",
            "telefone": "(61) 98888-1111",
        },
    )
    if c1_criado:
        cliente1.set_password("cliente123")
        cliente1.save()

    endereco1, _ = Endereco.objects.get_or_create(
        usuario=cliente1,
        cep="72870-000",
        lagradouro="Rua das Flores",
        numero="142",
        defaults={
            "complemento": "Casa B",
            "bairro": "Centro",
            "principal": True,
        },
    )

    cliente2, c2_criado = Usuario.objects.get_or_create(
        username="ana_costa",
        defaults={
            "first_name": "Ana",
            "last_name": "Costa",
            "email": "ana@email.com",
            "telefone": "(61) 98888-2222",
        },
    )
    if c2_criado:
        cliente2.set_password("cliente123")
        cliente2.save()

    return cliente1, endereco1, cliente2


def vincular_imagem_produto(produto, nome_arquivo):
    if not nome_arquivo or produto.imagem:
        return

    caminho_imagem = MOCK_ASSETS_DIR / nome_arquivo
    if not caminho_imagem.exists():
        print(
            f" [!] Aviso: imagem '{nome_arquivo}' não encontrada em {MOCK_ASSETS_DIR}"
        )
        return

    with caminho_imagem.open("rb") as arquivo_img:
        produto.imagem.save(nome_arquivo, File(arquivo_img), save=True)


def criar_catalogo_e_fornadas():
    categorias_dados = [
        ("Pães Tradicionais", "paes-tradicionais"),
        ("Pães Especiais", "paes-especiais"),
        ("Bolos e Doces", "bolos-e-doces"),
        ("Salgados", "salgados"),
    ]
    categorias = {}
    for nome, slug in categorias_dados:
        cat, _ = Categoria.objects.get_or_create(slug=slug, defaults={"nome": nome})
        categorias[slug] = cat

    produtos_dados = [
        {
            "categoria": categorias["paes-tradicionais"],
            "nome": "Pão Francês",
            "descricao": "Casca crocante e miolo macio, assado em fornadas contínuas ao longo do dia.",
            "preco": Decimal("1.50"),
            "estoque_disponivel": 60,
            "eh_pao": True,
            "arquivo_imagem": "pao-frances.jpg",
        },
        {
            "categoria": categorias["paes-especiais"],
            "nome": "Baguete Rústica",
            "descricao": "Fermentação natural de 18 horas com farinha especial e crosta dourada.",
            "preco": Decimal("8.90"),
            "estoque_disponivel": 14,
            "eh_pao": True,
            "arquivo_imagem": "baguete-rustica.jpg",
        },
        {
            "categoria": categorias["paes-especiais"],
            "nome": "Pão Integral Multicereais",
            "descricao": "Preparado com aveia, linhaça, chia e sementes de girassol.",
            "preco": Decimal("11.50"),
            "estoque_disponivel": 10,
            "eh_pao": True,
            "arquivo_imagem": "pao-integral-multicereais.jpg",
        },
        {
            "categoria": categorias["paes-tradicionais"],
            "nome": "Pão de Queijo Mineiro",
            "descricao": "Receita tradicional com queijo meia cura assado na hora.",
            "preco": Decimal("3.50"),
            "estoque_disponivel": 25,
            "eh_pao": True,
            "arquivo_imagem": "pao-de-queijo-mineiro.jpg",
        },
        {
            "categoria": categorias["bolos-e-doces"],
            "nome": "Bolo de Fubá Cremoso",
            "descricao": "Fatia generosa com toque de erva-doce e camada cremosa.",
            "preco": Decimal("7.00"),
            "estoque_disponivel": 12,
            "eh_pao": False,
            "arquivo_imagem": "bolo-de-fuba-cremoso.jpg",
        },
        {
            "categoria": categorias["salgados"],
            "nome": "Croissant de Presunto e Queijo",
            "descricao": "Massa folhada amanteigada recheada com presunto magro e muçarela.",
            "preco": Decimal("9.50"),
            "estoque_disponivel": 4,  # Estoque propositalmente baixo para testar alerta no Admin
            "eh_pao": False,
            "arquivo_imagem": "croissant-de-presunto-e-queijo.jpg",
        },
    ]

    produtos = {}
    for item in produtos_dados:
        dados_produto = item.copy()
        nome_arquivo = dados_produto.pop("arquivo_imagem", None)

        prod, _ = Produto.objects.get_or_create(
            nome=dados_produto["nome"],
            defaults=dados_produto,
        )
        vincular_imagem_produto(prod, nome_arquivo)
        produtos[prod.nome] = prod

    agora = timezone.localtime()
    fornadas_dados = [
        (
            produtos["Pão Francês"],
            agora.time().replace(second=0, microsecond=0),
            80,
            Fornada.Status.DISPONIVEL,
        ),
        (
            produtos["Pão de Queijo Mineiro"],
            (agora + timedelta(minutes=25)).time().replace(second=0, microsecond=0),
            40,
            Fornada.Status.ASSANDO,
        ),
        (
            produtos["Baguete Rústica"],
            (agora + timedelta(hours=1)).time().replace(second=0, microsecond=0),
            20,
            Fornada.Status.ASSANDO,
        ),
    ]

    for produto, horario, qtd, status in fornadas_dados:
        Fornada.objects.get_or_create(
            produto=produto,
            status=status,
            defaults={
                "horario_previsto": horario,
                "quantidade_produzida": qtd,
            },
        )

    return produtos


def criar_pedidos_exemplo(cliente1, endereco1, cliente2, produtos):
    if Pedido.objects.exists():
        return

    agora = timezone.now()

    # 1. Pedido Finalizado com Avaliação (alimenta indicador de qualidade)
    pedido_finalizado = Pedido.objects.create(
        usuario=cliente1,
        tipo_recebimento=Pedido.TipoRecebimento.RETIRADA,
        horario_agendado=agora - timedelta(hours=2),
        status=Pedido.Status.FINALIZADO,
        observacoes="Pão bem moreninho, por favor.",
    )
    ItemPedido.objects.create(
        pedido=pedido_finalizado,
        produto=produtos["Pão Francês"],
        quantidade=10,
        preco_unitario=produtos["Pão Francês"].preco,
    )
    ItemPedido.objects.create(
        pedido=pedido_finalizado,
        produto=produtos["Bolo de Fubá Cremoso"],
        quantidade=1,
        preco_unitario=produtos["Bolo de Fubá Cremoso"].preco,
    )
    AvaliacaoPedido.objects.create(
        pedido=pedido_finalizado,
        nota=5,
        comentario="Pão francês saiu super quentinho e retirei no balcão sem pegar fila!",
    )

    # 2. Pedido Pronto para Retirada Expressa
    pedido_pronto = Pedido.objects.create(
        usuario=cliente2,
        tipo_recebimento=Pedido.TipoRecebimento.RETIRADA,
        horario_agendado=agora + timedelta(minutes=15),
        status=Pedido.Status.PRONTO,
    )
    ItemPedido.objects.create(
        pedido=pedido_pronto,
        produto=produtos["Pão de Queijo Mineiro"],
        quantidade=6,
        preco_unitario=produtos["Pão de Queijo Mineiro"].preco,
    )

    # 3. Pedido Pendente para Entrega em Domicílio
    pedido_entrega = Pedido.objects.create(
        usuario=cliente1,
        endereco_entrega=endereco1,
        tipo_recebimento=Pedido.TipoRecebimento.ENTREGA,
        horario_agendado=agora + timedelta(minutes=45),
        status=Pedido.Status.PENDENTE,
        observacoes="Tocar interfone da Casa B.",
    )
    ItemPedido.objects.create(
        pedido=pedido_entrega,
        produto=produtos["Baguete Rústica"],
        quantidade=2,
        preco_unitario=produtos["Baguete Rústica"].preco,
    )


@transaction.atomic
def run():
    print("Iniciando população do banco de dados...")
    grupo = criar_grupo_operacional()
    cliente1, endereco1, cliente2 = criar_usuarios(grupo)
    produtos = criar_catalogo_e_fornadas()
    criar_pedidos_exemplo(cliente1, endereco1, cliente2, produtos)
    print("Banco populado com sucesso!")
    print(" -> Diretora (Admin): usuario 'maria' | senha 'admin123'")
    print(" -> Balcão (Staff):    usuario 'balcao' | senha 'balcao123'")
    print(" -> Cliente teste:     usuario 'joao_silva' | senha 'cliente123'")


if __name__ == "__main__":
    run()
