from django.shortcuts import render

from .models import Categoria, Produto


def lista_produtos(request) -> None:  # noqa: ANN001
    categorias = Categoria.objects.all()
    produtos = Produto.objects.select_related("categoria").filter(ativo=True)

    categoria_slug = request.GET.get("categoria")
    busca = request.GET.get("q", "").strip()

    if categoria_slug:
        produtos = produtos.filter(categoria__slug=categoria_slug)

    if busca:
        produtos = produtos.filter(nome__icontains=busca)

    context = {
        "categorias": categorias,
        "produtos": produtos,
        "categoria_atual": categoria_slug,
        "busca": busca,
    }
    return render(request, "catalogo/lista.html", context)
