import uuid

from catalogo.models import Produto
from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from usuarios.models import Endereco
from decimal import Decimal


def gerar_codigo_retirada() -> str:
    return f"PAD-{uuid.uuid4().hex[:4].upper()}"


class Pedido(models.Model):
    class TipoRecebimento(models.TextChoices):
        RETIRADA = "RETIRADA", "Retirada Expressa na Loja"
        ENTREGA = "ENTREGA", "Entrega em Domicílio"

    class Status(models.TextChoices):
        PENDENTE = "PENDENTE", "Aguardando confirmação"
        EM_PREPARO = "EM_PREPARO", "Em separação"
        PRONTO = "PRONTO", "Pronto para retirada / entrega"
        FINALIZADO = "FINALIZADO", "Finalizado"
        CANCELADO = "CANCELADO", "Cancelado"

    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="pedidos"
    )
    endereco_entrega = models.ForeignKey(
        Endereco, on_delete=models.SET_NULL, null=True, blank=True
    )
    tipo_recebimento = models.CharField(
        "Recebimento",
        max_length=15,
        choices=TipoRecebimento.choices,
        default=TipoRecebimento.RETIRADA,
    )
    horario_agendado = models.DateTimeField("Horário agendado")
    codigo_retirada = models.CharField(
        "Código de retirada",
        max_length=10,
        unique=True,
        default=gerar_codigo_retirada,
        editable=False,
    )
    status = models.CharField(
        "Status", max_length=15, choices=Status.choices, default=Status.PENDENTE
    )
    observacoes = models.CharField("Observações", max_length=255, blank=True)
    criado_em = models.DateTimeField("Criado em", auto_now_add=True)

    class Meta:
        verbose_name = "Pedido"
        verbose_name_plural = "Pedidos"
        ordering = ["-criado_em"]

    @property
    def total(self):
        return sum((item.subtotal for item in self.itens.all()), Decimal("0.00"))

    def __str__(self) -> str:
        return f"#{self.codigo_retirada} - {self.usuario}"


class ItemPedido(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name="itens")
    produto = models.ForeignKey(Produto, on_delete=models.PROTECT)
    quantidade = models.PositiveIntegerField("Quantidade", default=1)
    preco_unitario = models.DecimalField(
        "Preço unitário", max_digits=8, decimal_places=2
    )

    @property
    def subtotal(self) -> float:
        return self.quantidade * self.preco_unitario

    def __str__(self) -> str:
        return f"{self.quantidade}x {self.produto.nome}"


class AvaliacaoPedido(models.Model):
    pedido = models.OneToOneField(
        Pedido, on_delete=models.CASCADE, related_name="avaliacao"
    )
    nota = models.PositiveSmallIntegerField(
        "Nota (1 a 5)", validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    comentario = models.TextField("Comentário sobre a qualidade", blank=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Avaliação de Pedido"
        verbose_name_plural = "Avaliações de Pedidos"

    def __str__(self) -> str:
        return f"Pedido {self.pedido.codigo_retirada} - Nota {self.nota}/5"
