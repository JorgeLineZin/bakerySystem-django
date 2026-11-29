from catalogo.models import Fornada, Produto
from django.shortcuts import render


def home(request):  # noqa: ANN001, ANN201
    fornadas_ativas = (
        Fornada.objects.select_related("produto")
        .exclude(status=Fornada.Status.ESGOTADO)
        .order_by("horario_previsto")
    )
    produtos_destaque = Produto.objects.select_related("categoria").filter(
        ativo=True, estoque_disponivel__gt=0
    )[:6]
    context = {
        "fornadas": fornadas_ativas,
        "produtos_destaque": produtos_destaque,
    }
    return render(request, "core/home.html", context)
