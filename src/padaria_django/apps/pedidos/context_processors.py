from .carrinho import Carrinho


def carrinho(request):  # noqa: ANN001, ANN201
    return {"carrinho": Carrinho(request)}
