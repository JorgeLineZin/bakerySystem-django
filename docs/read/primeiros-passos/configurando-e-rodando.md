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

=== "Linux / macOS"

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

=== "Windows (PowerShell)"

    === "uv"

        ```powershell
        uv run python src/padaria_django/manage.py migrate
        uv run python src/padaria_django/seeder.py
        ```

    === "python padrão"

        ```powershell
        python src/padaria_django/manage.py migrate
        python src/padaria_django/seeder.py
        ```

=== "Windows (CMD)"

    === "uv"

        ```cmd
        uv run python src/padaria_django/manage.py migrate
        uv run python src/padaria_django/seeder.py
        ```

    === "python padrão"

        ```cmd
        python src/padaria_django/manage.py migrate
        python src/padaria_django/seeder.py
        ```

## Opcional: criar um superusuário próprio

=== "Linux / macOS"

    === "uv"

        ```bash
        uv run python src/padaria_django/manage.py createsuperuser
        ```

    === "python padrão"

        ```bash
        source .venv/bin/activate
        python src/padaria_django/manage.py createsuperuser
        ```

=== "Windows (PowerShell)"

    === "uv"

        ```powershell
        uv run python src/padaria_django/manage.py createsuperuser
        ```

    === "python padrão"

        ```powershell
        .venv\Scripts\Activate.ps1
        python src/padaria_django/manage.py createsuperuser
        ```

=== "Windows (CMD)"

    === "uv"

        ```cmd
        uv run python src/padaria_django/manage.py createsuperuser
        ```

    === "python padrão"

        ```cmd
        .venv\Scripts\activate.bat
        python src/padaria_django/manage.py createsuperuser
        ```

## 3. Iniciar o servidor

=== "Linux / macOS"

    === "uv"

        ```bash
        uv run python src/padaria_django/manage.py runserver
        ```

    === "python padrão"

        ```bash
        source .venv/bin/activate
        python src/padaria_django/manage.py runserver
        ```

=== "Windows (PowerShell)"

    === "uv"

        ```powershell
        uv run python src/padaria_django/manage.py runserver
        ```

    === "python padrão"

        ```powershell
        .venv\Scripts\Activate.ps1
        python src/padaria_django/manage.py runserver
        ```

=== "Windows (CMD)"

    === "uv"

        ```cmd
        uv run python src/padaria_django/manage.py runserver
        ```

    === "python padrão"

        ```cmd
        .venv\Scripts\activate.bat
        python src/padaria_django/manage.py runserver
        ```

## Executar somente a documentação

=== "Linux / macOS"

    === "uv"

        ```bash
        uv run mkdocs serve --dev-addr 127.0.0.1:8001
        ```

    === "pip"

        ```bash
        source .venv/bin/activate
        python -m mkdocs serve --dev-addr 127.0.0.1:8001
        ```

=== "Windows (PowerShell)"

    === "uv"

        ```powershell
        uv run mkdocs serve --dev-addr 127.0.0.1:8001
        ```

    === "pip"

        ```powershell
        .venv\Scripts\Activate.ps1
        python -m mkdocs serve --dev-addr 127.0.0.1:8001
        ```

=== "Windows (CMD)"

    === "uv"

        ```cmd
        uv run mkdocs serve --dev-addr 127.0.0.1:8001
        ```

    === "pip"

        ```cmd
        .venv\Scripts\activate.bat
        python -m mkdocs serve --dev-addr 127.0.0.1:8001
        ```

A documentação ficará disponível em `http://127.0.0.1:8001/`
