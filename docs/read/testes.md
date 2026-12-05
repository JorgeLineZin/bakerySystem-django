# Testes automatizados

Os testes usam o framework de testes do Django e criam uma base de dados temporária
isolada da base configurada para desenvolvimento.

## Executar os testes

Na raiz do projeto, execute todos os testes com uma das opções abaixo.

=== "uv"

    ```bash
    uv run python src/padaria_django/manage.py test
    ```

=== "python padrão"

    ```bash
    python src/padaria_django/manage.py test
    ```

Para executar somente os testes da aplicação de pedidos:

=== "uv"

    ```bash
    uv run python src/padaria_django/manage.py test pedidos
    ```

=== "python padrão"

    ```bash
    python src/padaria_django/manage.py test pedidos
    ```

O arquivo `src/padaria_django/apps/pedidos/tests.py` contém os testes atuais do
fluxo de pedidos.

## Cobertura atual

| Teste | Comportamento validado |
| --- | --- |
| `test_carrinho_respeita_limite_de_estoque` | Ao adicionar uma quantidade maior que o estoque, o carrinho mantém apenas a quantidade disponível. |
| `test_checkout_retirada_gera_codigo_e_desconta_estoque` | O checkout por retirada cria o pedido, gera um código iniciado por `PAD-`, calcula o total e atualiza o estoque. |
| `test_bloqueia_avaliacao_de_pedido_nao_finalizado` | A avaliação de um pedido com status diferente de finalizado é bloqueada e redireciona para a página dos pedidos do usuário. |
