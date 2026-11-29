from django.urls import path

from . import views

app_name = "pedidos"

urlpatterns = [
    path("carrinho/", views.detalhe_carrinho, name="carrinho"),
    path(
        "carrinho/adicionar/<int:produto_id>/",
        views.adicionar_ao_carrinho,
        name="adicionar",
    ),
    path(
        "carrinho/atualizar/<int:produto_id>/",
        views.atualizar_carrinho,
        name="atualizar",
    ),
    path(
        "carrinho/remover/<int:produto_id>/", views.remover_do_carrinho, name="remover"
    ),
    path("checkout/", views.checkout, name="checkout"),
    path("confirmacao/<int:pedido_id>/", views.confirmacao_pedido, name="confirmacao"),
    path("meus-pedidos/", views.meus_pedidos, name="meus_pedidos"),
    path("avaliar/<int:pedido_id>/", views.avaliar_pedido, name="avaliar"),
]
