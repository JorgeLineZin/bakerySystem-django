# Padaria Fornada Certa

**Padaria Fornada Certa** é uma aplicação web desenvolvida em Django para reduzir filas
no balcão, evitar deslocamentos desnecessários e melhorar o controle de qualidade e
disponibilidade dos produtos da padaria.

## Objetivo

Permitir que os clientes consultem o catálogo e as próximas fornadas, reservem produtos,
escolham retirada ou entrega e acompanhem seus pedidos. Ao mesmo tempo, a equipe pode
administrar produtos, estoque, fornadas e pedidos em um painel centralizado.

## Principais recursos

- **Radar de Fornadas:** mostra pães no forno, disponíveis ou esgotados.
- **Catálogo:** permite filtrar por categoria e pesquisar produtos.
- **Carrinho de compras:** mantém os itens na sessão e respeita o estoque.
- **Checkout:** oferece retirada expressa ou entrega em endereço cadastrado.
- **Histórico:** exibe status, itens, horário agendado e total de cada pedido.
- **Avaliações:** libera uma nota de 1 a 5 para pedidos já finalizados.
- **Painel administrativo:** apresenta métricas de pedidos, fornadas, estoque e qualidade.

## Aplicação em funcionamento

| Área | Endereço local |
| --- | --- |
| Página inicial | `http://127.0.0.1:8000/` |
| Painel administrativo | `http://127.0.0.1:8000/admin/` |
| documentação | `http://127.0.0.1:8001/` (servidor MkDocs) |

## Navegação desta documentação

1. Comece pela [Instalação](read/primeiros-passos/instalacao.md).
2. Entenda os módulos e as regras em [Arquitetura e Regras de Negócio](read/arquitetura-e-regras.md).
3. Consulte o [Manual de Uso](read/manual-de-uso.md) para operar o sistema.
