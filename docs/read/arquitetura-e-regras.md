# Arquitetura e Regras de Negócio

## Visão geral

O projeto usa Django com uma arquitetura baseada em aplicativos locais. Os módulos
mantêm responsabilidades separadas e compartilham os modelos Django no banco SQLite.

```mermaid
flowchart LR
    Navegador --> Core
    Navegador --> Usuarios
    Navegador --> Catalogo
    Navegador --> Pedidos
    Usuarios --> DjangoAuth
    Pedidos --> SQLite
    Catalogo --> SQLite
    Usuarios --> SQLite
    Core --> Catalogo
    Pedidos --> Catalogo
    Pedidos --> Usuarios
```

## Aplicativos

### `core`

Página inicial, radar de fornadas e produtos disponíveis para pedido.

### `usuarios`

Autenticação, cadastro de clientes, telefone e endereços. `Usuario` estende
`AbstractUser` e `Endereco` pode ser marcado como principal.

### `catalogo`

Categorias, produtos e fornadas. Os produtos podem participar do radar de fornadas,
possuem preço, foto, estoque e situação ativa no catálogo.

### `pedidos`

Carrinho em sessão, checkout, itens do pedido, histórico e avaliações.

## Modelos principais

| Modelo | Responsabilidade |
| --- | --- |
| `Usuario` | Conta de acesso e telefone do cliente |
| `Endereco` | Endereço de entrega vinculado a um usuário |
| `Categoria` | Agrupamento e filtro dos produtos |
| `Produto` | Dados comerciais, imagem e estoque disponível |
| `Fornada` | Previsão, quantidade e situação da produção de pães |
| `Pedido` | Modalidade, horário, status, observações e código de retirada |
| `ItemPedido` | Produto, quantidade e preço registrado no pedido |
| `AvaliacaoPedido` | Nota de 1 a 5 e comentário de pedidos finalizados |

## Fluxo de compra

```mermaid
sequenceDiagram
    participant C as Cliente
    participant S as Sistema
    participant E as Estoque
    C->>S: Seleciona produto
    S->>E: Consulta disponibilidade
    S-->>C: Adiciona item ao carrinho
    C->>S: Informa retirada ou entrega
    C->>S: Confirma horário e observações
    S->>E: Bloqueia e atualiza registros no banco
    E-->>S: Confirma estoque suficiente
    S-->>C: Gera pedido e código de retirada
```

## Regras importantes

### Estoque

- Um produto esgotado não pode ser adicionado ao carrinho.
- O carrinho limita automaticamente a quantidade ao estoque disponível.
- Na confirmação do pedido, o estoque é bloqueado e debitado dentro de uma transação.
- Se houver falta no momento da confirmação, o pedido não é criado.

### Carrinho

Os itens ficam no armazenamento da sessão com a chave `carrinho`. Cada item armazena o
identificador do produto e a quantidade. O valor total é calculado a partir do preço atual
e da quantidade reservada.

### Pedidos

Os pedidos podem ser de **Retirada Expressa** ou **Entrega em Domicílio**. O horário
agendado precisa ser futuro. Para entrega, o cliente deve selecionar um endereço cadastrado.
O código de retirada é único e criado automaticamente.

Os estados disponíveis são:

1. `PENDENTE`: aguardando confirmação.
2. `EM_PREPARO`: pedido em separação.
3. `PRONTO`: pronto para retirada ou entrega.
4. `FINALIZADO`: operação concluída.
5. `CANCELADO`: pedido cancelado.

### Avaliação

Um usuário só pode avaliar o próprio pedido. A avaliação fica disponível somente após o
pedido ser marcado como finalizado e permite uma única avaliação por pedido.

### Painel administrativo

O painel inclui ações para avançar pedidos, atualizar o status de fornadas e fornecer
indicadores de pedidos ativos, produtos quentes, estoque baixo e média das avaliações.
O grupo `Equipe Operacional` recebe permissões de visualização e alteração para produtos,
fornadas e pedidos.
