# Instalação e Configuração

## Pré-requisitos

* **Python 3.13** (recomendado Python 3.14)
* **Git**

> [!TIP] Recomendação
> Para uma melhor experiencia recomendo utilizar a ferramenta [UV](https://docs.astral.sh/uv/)

---

## 1. Clonar o repositório

```bash
git clone <>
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
