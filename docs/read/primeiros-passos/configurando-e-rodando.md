# Configurando e rodando

## 1. Configurar variáveis de ambiente

Crie o arquivo `.env` na raiz do projeto (baseado no `.env.example`)

=== "Linux / macOS"

    ```bash
    cp .env.example .env
    ```

=== "Windows (PowerShell)"

    ```shell
    cp .env.example .env
    ```

    ou

    ```shell
    Copy-Item .env.example .env
    ```

=== "Windows (CMD)"

    ```cmd
    copy .env.example .env
    ```

**Gere uma `SECRET_KEY` e cole no `.env` entre aspas simples**

=== "uv"

    ```bash
    uv run python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
    ```

=== "python padrão"

    ```bash
    python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
    ```

> [!NOTE] O arquivo `.env.example` na raiz do projeto contém o formato de referência das variáveis.

## 2. Criar e popular o banco de dados

=== "uv"

    ```bash
    uv run python src/padaria_django/manage.py migrate
    uv run python src/padaria_django/seeder.py
    ```

=== "python padrão"

    ```bash
    python src/padaria_django/manage.py migrate
    python src/padaria_django/seeder.py
    ```

## Opcional: criar um superusuário próprio

=== "uv"

    ```bash
    uv run python src/padaria_django/manage.py createsuperuser
    ```

=== "python padrão"

    ```bash
    python src/padaria_django/manage.py createsuperuser
    ```

## 3. Iniciar o servidor

O comando `runserver` gera a documentação automaticamente. Com o Django ativo, acesse a aplicação em `http://127.0.0.1:8000/` e a documentação em `http://127.0.0.1:8000/docs/`.

=== "uv"

    ```bash
    uv run python src/padaria_django/manage.py runserver
    ```

=== "python padrão"

    ```bash
    python src/padaria_django/manage.py runserver
    ```

## Executar somente a documentação

Para iniciar somente a documentação, sem o servidor Django, use um dos comandos abaixo. Ela ficará disponível em `http://127.0.0.1:8001/`.

=== "uv"

    ```bash
    uv run mkdocs serve --dev-addr 127.0.0.1:8001
    ```

=== "pip"

    ```bash
    python -m mkdocs serve --dev-addr 127.0.0.1:8001
    ```

## Executar os testes

=== "uv"

    ```bash
    uv run python src/padaria_django/manage.py test pedidos
    ```

=== "python padrão"

    ```bash
    python src/padaria_django/manage.py test pedidos
    ```

Os testes atuais verificam o limite do carrinho pelo estoque, o checkout com retirada
e a criação do código de retirada, além do bloqueio de avaliações antes da finalização.
Consulte a página [Testes Automatizados](../testes.md) para detalhes.
