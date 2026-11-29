from django import template
from django.db.models import Avg
from catalogo.models import Fornada, Produto
from pedidos.models import AvaliacaoPedido, Pedido

register = template.Library()

@register.simple_tag
def obter_metricas_padaria():
    pedidos_ativos = Pedido.objects.filter(
        status__in=[Pedido.Status.PENDENTE, Pedido.Status.EM_PREPARO]
    ).count()
    pedidos_prontos = Pedido.objects.filter(status=Pedido.Status.PRONTO).count()
    fornadas_quentes = Fornada.objects.filter(status=Fornada.Status.DISPONIVEL).count()
    fornadas_forno = Fornada.objects.filter(status=Fornada.Status.ASSANDO).count()
    estoque_baixo = Produto.objects.filter(ativo=True, estoque_disponivel__lte=5).count()
    media_nota = AvaliacaoPedido.objects.aggregate(media=Avg("nota"))["media"]

    return {
        "pedidos_ativos": pedidos_ativos,
        "pedidos_prontos": pedidos_prontos,
        "fornadas_quentes": fornadas_quentes,
        "fornadas_forno": fornadas_forno,
        "estoque_baixo": estoque_baixo,
        "media_nota": f"{media_nota:.1f}" if media_nota else "—",
    }
