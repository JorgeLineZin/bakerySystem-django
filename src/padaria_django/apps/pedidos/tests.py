from datetime import timedelta
from decimal import Decimal

from catalogo.models import Categoria, Produto
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from pedidos.models import Pedido
from usuarios.models import Usuario


class FluxoPedidoTests(TestCase):
    def setUp(self):
        self.usuario = Usuario.objects.create_user(
            username="cliente_teste",
            password="senha123",
            first_name="Cliente Teste",
        )
        self.categoria = Categoria.objects.create(nome="Pães", slug="paes")
        self.pao = Produto.objects.create(
            categoria=self.categoria,
            nome="Pão Francês",
            preco=Decimal("1.50"),
            estoque_disponivel=5,
            eh_pao=True,
        )

    def test_carrinho_respeita_limite_de_estoque(self):
        self.client.post(
            reverse("pedidos:adicionar", args=[self.pao.id]),
            {"quantidade": 10},
        )
        carrinho = self.client.session.get("carrinho", {})
        self.assertEqual(carrinho[str(self.pao.id)], 5)

    def test_checkout_retirada_gera_codigo_e_desconta_estoque(self):
        self.client.force_login(self.usuario)
        self.client.post(
            reverse("pedidos:adicionar", args=[self.pao.id]),
            {"quantidade": 3},
        )

        horario_futuro = (timezone.localtime() + timedelta(hours=1)).strftime(
            "%Y-%m-%dT%H:%M"
        )
        resposta = self.client.post(
            reverse("pedidos:checkout"),
            {
                "tipo_recebimento": Pedido.TipoRecebimento.RETIRADA,
                "horario_agendado": horario_futuro,
                "observacoes": "Bem assado",
            },
        )

        self.assertEqual(resposta.status_code, 302)
        self.pao.refresh_from_db()
        self.assertEqual(self.pao.estoque_disponivel, 2)

        pedido = Pedido.objects.get(usuario=self.usuario)
        self.assertTrue(pedido.codigo_retirada.startswith("PAD-"))
        self.assertEqual(pedido.total, Decimal("4.50"))

    def test_bloqueia_avaliacao_de_pedido_nao_finalizado(self):
        self.client.force_login(self.usuario)
        pedido = Pedido.objects.create(
            usuario=self.usuario,
            tipo_recebimento=Pedido.TipoRecebimento.RETIRADA,
            horario_agendado=timezone.now() + timedelta(hours=1),
            status=Pedido.Status.EM_PREPARO,
        )

        resposta = self.client.get(reverse("pedidos:avaliar", args=[pedido.id]))
        self.assertRedirects(resposta, reverse("pedidos:meus_pedidos"))
