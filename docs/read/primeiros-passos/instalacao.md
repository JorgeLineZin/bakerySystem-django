# Instalação e Configuração

## Pré-requisitos

* **Python 3.13** (recomendado Python 3.14)
* **Git**

> [!TIP] Recomendação
> Para uma melhor experiencia recomendo utilizar a ferramenta [UV](https://docs.astral.sh/uv/)

---

## Repositórios disponíveis em

* <a href="https://github.com/JorgeLineZin/bakerySystem-django" target="_blank" rel="noopener noreferrer">GitHub</a>
* <a href="https://gitlab.com/ylippe/bakerysystem-django" target="_blank" rel="noopener noreferrer">GitLab</a>

## 1. Clonar o repositório

=== "GitHub"

    ```bash
    git clone https://github.com/JorgeLineZin/bakerySystem-django.git
    cd padaria-django
    ```

=== "GitLab"

    ```bash
    git clone https://gitlab.com/ylippe/bakerysystem-django.git
    cd padaria-django
    ```

---

=== "uv"

    ## 1. Criar ambiente virtual e instalar dependências

    ```bash
    uv sync
    ```

    ## 2. Ative o ambiente virtual


    === "Linux / macOS"

        ```bash
        source .venv/bin/activate
        ```

    === "Windows (PowerShell)"

        ```shell
        .venv\Scripts\Activate.ps1
        ```

    === "Windows (CMD)"

        ```shell
        .venv\Scripts\activate.bat
        ```

    !!! info
        no `uv` não é necessário ativar o ambiente virtual ao não ser que queira executar os comandos sem a necessidade do `uv run <comando>`

=== "python padrão"

    ## 1. Criar ambiente virtual

    ```bash
    python -m venv .venv
    ```

    ## 2. Ative o ambiente virtual

    === "Linux / macOS"

        ```bash
        source .venv/bin/activate
        ```

    === "Windows (PowerShell)"

        ```shell
        .venv\Scripts\Activate.ps1
        ```

    === "Windows (CMD)"

        ```shell
        .venv\Scripts\activate.bat
        ```

    > [!NOTE] Mantenha o ambiente `.venv` ativado no terminal enquanto executa os comandos das etapas seguintes.

    ## 3. Instale as dependências listadas em `requirements.txt`

    ```bash
    pip install -r requirements.txt
    ```
