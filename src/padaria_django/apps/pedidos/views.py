from catalogo.models import Produto
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .carrinho import Carrinho
from .forms import AvaliacaoForm, CheckoutForm
from .models import ItemPedido, Pedido


class EstoqueInsuficienteError(Exception):
    pass


def _formatar_brl(valor):
    return f"{valor:.2f}".replace(".", ",")


def detalhe_carrinho(request):
    carrinho = Carrinho(request)
    return render(request, "pedidos/carrinho.html", {"carrinho": carrinho})


@require_POST
def adicionar_ao_carrinho(request, produto_id):
    carrinho = Carrinho(request)
    produto = get_object_or_404(Produto, id=produto_id, ativo=True)

    if produto.estoque_disponivel == 0:
        messages.error(request, f"{produto.nome} está esgotado no momento.")
        return redirect("catalogo:lista")
    try:
        quantidade = max(1, int(request.POST.get("quantidade", 1)))
    except ValueError:
        quantidade = 1

    limitado = carrinho.adicionar(produto, quantidade=quantidade)
    if limitado:
        messages.warning(
            request,
            f"QUantidade de {produto.nome} ajustada ao limite disponível em estoque ({produto.estoque_disponivel} un.).",
        )
    else:
        messages.success(request, f"{produto.nome} adicionado ao carrinho.")

    proxima_url = request.META.get("HTTP_REFERER", "")
    if proxima_url and url_has_allowed_host_and_scheme(
        proxima_url, allowed_hosts={request.get_host()}
    ):
        return redirect(proxima_url)
    return redirect("catalogo:lista")


@require_POST
def atualizar_carrinho(request, produto_id):
    carrinho = Carrinho(request)
    produto = get_object_or_404(Produto, id=produto_id, ativo=True)

    try:
        quantidade = max(1, int(request.POST.get("quantidade", 1)))
    except ValueError:
        quantidade = 1

    limitado = carrinho.adicionar(produto, quantidade=quantidade, substituir=True)
    qtd_final = carrinho.carrinho.get(str(produto.id), 1)
    subtotal = produto.preco * qtd_final

    if request.headers.get("x-requested-with") == "XMLHttpRequest":
        return JsonResponse(
            {
                "quantidade": qtd_final,
                "subtotal": _formatar_brl(subtotal),
                "total": _formatar_brl(carrinho.get_total()),
                "total_itens": len(carrinho),
                "limitado": limitado,
                "estoque_max": produto.estoque_disponivel,
            }
        )
    if limitado:
        messages.warning(
            request,
            f"Estoque máximo disponível para {produto.nome}: {produto.estoque_disponivel} un.",
        )
    return redirect("pedidos:carrinho")


@require_POST
def remover_do_carrinho(request, produto_id):
    carrinho = Carrinho(request)
    carrinho.remover(produto_id)
    messages.info(request, "Item removido do carrinho.")
    return redirect("pedidos:carrinho")


@login_required
def checkout(request):
    carrinho = Carrinho(request)
    if len(carrinho) == 0:
        messages.warning(request, "Seu carrinho está vazio.")
        return redirect("catalogo:lista")

    if request.method == "POST":
        form = CheckoutForm(request.POST, usuario=request.user)
        if form.is_valid():
            try:
                with transaction.atomic():
                    pedido = form.save(commit=False)
                    pedido.usuario = request.user
                    pedido.save()

                    itens_carrinho = list(carrinho)
                    produtos_ids = [item["produto"].id for item in itens_carrinho]
                    produtos_lock = {
                        p.id: p
                        for p in Produto.objects.select_for_update().filter(
                            id__in=produtos_ids
                        )
                    }

                    for item in itens_carrinho:
                        produto = produtos_lock[item["produto"].id]
                        if produto.estoque_disponivel < item["quantidade"]:
                            raise EstoqueInsuficienteError(
                                f"Estoque insuficiente para {produto.nome} (restam {produto.estoque_disponivel} un.)."
                            )

                        ItemPedido.objects.create(
                            pedido=pedido,
                            produto=produto,
                            quantidade=item["quantidade"],
                            preco_unitario=produto.preco,
                        )
                        produto.estoque_disponivel -= item["quantidade"]
                        produto.save(update_fields=["estoque_disponivel"])

                carrinho.limpar()
                messages.success(request, "Pedido registrado com sucesso!")
                return redirect("pedidos:confirmacao", pedido_id=pedido.id)

            except EstoqueInsuficienteError as erro:
                messages.error(request, str(erro))
                return redirect("pedidos:carrinho")
    else:
        form = CheckoutForm(usuario=request.user)

    return render(
        request, "pedidos/checkout.html", {"carrinho": carrinho, "form": form}
    )


@login_required
def confirmacao_pedido(request, pedido_id):
    pedido = get_object_or_404(
        Pedido.objects.prefetch_related("itens__produto"),
        id=pedido_id,
        usuario=request.user,
    )
    return render(request, "pedidos/confirmacao.html", {"pedido": pedido})


@login_required
def meus_pedidos(request):
    pedidos = (
        Pedido.objects.filter(usuario=request.user)
        .select_related("endereco_entrega", "avaliacao")
        .prefetch_related("itens__produto")
    )
    return render(request, "pedidos/meus_pedidos.html", {"pedidos": pedidos})


@login_required
def avaliar_pedido(request, pedido_id):
    pedido = get_object_or_404(Pedido, id=pedido_id, usuario=request.user)

    if pedido.status != Pedido.Status.FINALIZADO:
        messages.warning(request, "Você só pode avaliar pedidos ja finalizados.")
        return redirect("pedidos:meus_pedidos")

    if hasattr(pedido, "avaliação"):
        messages.info(request, "Este pedido já foi avaliado.")
        return redirect("pedidos:meus_pedidos")

    if request.method == "POST":
        form = AvaliacaoForm(request.POST)
        if form.is_valid():
            avaliacao = form.save(commit=False)
            avaliacao.pedido = pedido
            avaliacao.save()
            messages.success(
                request,
                "Obrigado! Sua avaliação nos ajuda a manter uma ótima qualidade",
            )
            return redirect("pedidos:meus_pedidos")
    else:
        form = AvaliacaoForm()

    return render(request, "pedidos/avaliar.html", {"pedido": pedido, "form": form})
