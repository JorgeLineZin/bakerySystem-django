from decimal import Decimal

from catalogo.models import Produto

CARRINHO_SESSION_ID = "carrinho"


class Carrinho:
    def __init__(self, request) -> None:  # noqa: ANN001
        self.session = request.session
        carrinho = self.session.get(CARRINHO_SESSION_ID)
        if not carrinho:
            carrinho = self.session[CARRINHO_SESSION_ID] = {}
        self.carrinho = carrinho

    def adicionar(self, produto, quantidade=1, substituir=False):  # noqa: ANN001, ANN201, FBT002
        produto_id = str(produto.id)
        quantidade_atual = self.carrinho.get(produto_id, 0)
        nova_quantidade = quantidade if substituir else quantidade_atual + quantidade

        limitado_estoque = False
        if nova_quantidade > produto.estoque_disponivel:
            nova_quantidade = produto.estoque_disponivel
            limitado_estoque = True

        if nova_quantidade > 0:
            self.carrinho[produto_id] = nova_quantidade
        else:
            self.carrinho.pop(produto_id, None)

        self.salvar()
        return limitado_estoque

    def remover(self, produto_id) -> None:  # noqa: ANN001
        produto_id = str(produto_id)
        if produto_id in self.carrinho:
            del self.carrinho[produto_id]
            self.salvar()

    def limpar(self) -> None:
        self.session.pop(CARRINHO_SESSION_ID, None)
        self.salvar()

    def salvar(self) -> None:
        self.session.modified = True

    def __iter__(self):  # noqa: ANN204
        produto_ids = self.carrinho.keys()
        produtos = Produto.objects.filter(id__in=produto_ids, ativo=True)
        produtos_map = {str(p.id): p for p in produtos}

        for produto_id, quantidade in list(self.carrinho.items()):
            produto = produtos_map.get(produto_id)
            if not produto or produto.estoque_disponivel == 0:
                self.remover(produto_id)
                continue

            if quantidade > produto.estoque_disponivel:
                quantidade = produto.estoque_disponivel
                self.carrinho[produto_id] = quantidade
                self.salvar()

            yield {
                "produto": produto,
                "quantidade": quantidade,
                "preco_unitario": produto.preco,
                "subtotal": produto.preco * quantidade,
            }

    def __len__(self):  # noqa: ANN204
        return sum(self.carrinho.values())

    def get_total(self):  # noqa: ANN201
        return sum((item["subtotal"] for item in self), Decimal("0.00"))
