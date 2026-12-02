# Manual de Uso

## Cliente

### Criar conta

1. Acesse `http://127.0.0.1:8000/`.
2. Selecione **Entrar** e depois acesse o formulário de cadastro.
3. Informe nome de usuário, nome completo, e-mail, telefone e senha.
4. Após o cadastro, a sessão é iniciada automaticamente.

### Consultar o catálogo

1. Abra **Catálogo** no menu superior.
2. Use os filtros por categoria ou pesquise pelo nome.
3. Consulte o preço e a quantidade disponível.
4. Produtos esgotados não podem ser adicionados ao carrinho.

### Gerenciar o carrinho

1. Clique em **Adicionar** em um produto disponível.
2. Abra **Carrinho** no menu superior.
3. Use os botões `+` e `-` ou informe a quantidade.
4. Clique no ícone de lixo para remover um item.

A quantidade não pode ultrapassar o estoque atual do produto.

### Finalizar pedido

1. No carrinho, selecione **Finalizar Pedido**.
2. Informe horário futuro para retirada ou entrega.
3. Escolha **Retirada Expressa na Loja** ou **Entrega em Domicílio**.
4. Para entrega, selecione um endereço ou cadastre um novo endereço.
5. Adicione observações, se necessário.
6. Confirme o pedido.

Após a confirmação, o sistema mostra um código curto de retirada e registra o pedido no
histórico do usuário.

### Acompanhar pedidos

1. Abra **Meus Pedidos** no menu superior.
2. Consulte o código, status, itens, horário, modalidade e total.
3. Quando o pedido estiver finalizado, use **Avaliar Qualidade**.

O pedido só pode ser avaliado uma vez. A avaliação aceita nota de 1 a 5 e comentário opcional.

## Equipe da padaria

### Entrar no painel

1. Acesse `http://127.0.0.1:8000/admin/`.
2. Entre com uma conta marcada como membro da equipe.
3. A diretoria pode usar o usuário de demonstração `maria`; o grupo operacional pode usar `balcao`.

### Atualizar catálogo e estoque

1. Abra **Produtos** em Catálogo.
2. Use a pesquisa ou os filtros para encontrar o produto.
3. Edite preço, estoque, categoria, foto, atividade e a marcação de pão.
4. Itens com estoque de até 5 unidades aparecem como alerta.

### Gerenciar fornadas

1. Abra **Fornadas** em Catálogo.
2. Defina produto, horário previsto e quantidade produzida.
3. Selecione o status: **No Forno**, **Quentinho / Disponível** ou **Esgotado**.
4. Use a ação **Marcar como Quentinho e somar lote ao estoque** para concluir uma fornada
   e acrescentar a quantidade produzida ao estoque.

### Processar pedidos

1. Abra **Pedidos**.
2. Filtre por status ou modalidade.
3. Abra o pedido para conferir cliente, contato, endereço, horário e itens.
4. Use as ações administrativas para:
   - avançar para **Em separação**;
   - marcar como **Pronto**;
   - concluir como **Finalizado**.

Pedidos finalizados tornam-se elegíveis para avaliação pelo cliente.

## Dados de demonstração

Execute o seeder para criar categorias, produtos, fornadas, pedidos e usuários de exemplo:

```bash
uv run python src/padaria_django/seeder.py
```

| Usuário | Senha | Uso |
| --- | --- | --- |
| `maria` | `admin123` | Diretoria e painel administrativo |
| `balcao` | `balcao123` | Operação de produtos, fornadas e pedidos |
| `joao_silva` | `cliente123` | Cliente com endereço e pedidos |

Essas credenciais são exclusivamente de desenvolvimento e devem ser substituídas em produção.
