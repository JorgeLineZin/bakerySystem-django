# Padaria Fornada Certa — Sistema Web de Gestão e Pedidos

[![Python](https://img.shields.io/badge/python-%233670A0.svg?style=for-the-badge&logo=python&logoColor=ffdd54)](https://www.python.org/)
[![Django](https://img.shields.io/badge/django-%23092E20.svg?style=for-the-badge&logo=django&logoColor=white)](https://docs.djangoproject.com/pt-br/6.1/)
[![GPL v3](https://img.shields.io/badge/GPL_V3-%23801010.svg?style=for-the-badge&logo=gnu&logoColor=white)](./LICENSE)

Aplicação web desenvolvida em **Django** para modernizar o atendimento e o controle de produção de uma padaria, solucionando gargalos de **filas no balcão**, **deslocamentos desnecessários de clientes** e **controle de qualidade e frescor dos pães**.

<h2 align="center">📸 Preview do Projeto</h2>

<p align="center">
  <!-- Imagem 1: Destaque Principal (Vitrine Desktop) -->
  <img src="./docs/assets/readmeAssets/desktop-vitrine.png" alt="Vitrine e Radar de Fornadas" width="98%" />
</p>

<p align="center">
  <!-- Imagens 2, 3 e 4: Lado a lado -->
  <img src="./docs/assets/readmeAssets/mobile-vitrine.png" alt="Versão Mobile" width="32%" />
  <img src="./docs/assets/readmeAssets/painel-admin.png" alt="Painel de Gestão e Balcão" width="32%" />
  <img src="./docs/assets/readmeAssets/documentacao.png" alt="Documentação do Sistema" width="32%" />
</p>

## Funcionalidades

- Consulta de produtos por categoria e busca por nome.
- Radar de fornadas com status **No forno**, **Quentinho / Disponível** e **Esgotado**.
- Carrinho armazenado na sessão, com limite automático pela quantidade em estoque.
- Checkout com retirada expressa na loja ou entrega em endereço cadastrado.
- Histórico de pedidos e avaliação de pedidos finalizados.
- Painel administrativo com indicadores operacionais, estoque e qualidade.

## Guia de instalação e execução

Consulte o guia completo em [Instalação e Configuração](./docs/read/primeiros-passos/instalacao.md).

O projeto conta com documentação feita com [MkDocs](https://www.mkdocs.org/). Ao iniciar o Django, ela é gerada automaticamente e fica disponível em `/docs/`, na mesma porta `8000`. Também é possível executar somente a documentação na porta `8001`.

### Resumo rápido

<details>
    <summary>Com UV</summary>

#### Linux / macOS

```bash
uv sync
cp .env.example .env
uv run python src/padaria_django/manage.py migrate
uv run python src/padaria_django/seeder.py
uv run python src/padaria_django/manage.py runserver
```

#### Windows (PowerShell)

```powershell
uv sync
Copy-Item .env.example .env
uv run python src/padaria_django/manage.py migrate
uv run python src/padaria_django/seeder.py
uv run python src/padaria_django/manage.py runserver
```

#### Windows (CMD)

```cmd
uv sync
copy .env.example .env
uv run python src/padaria_django/manage.py migrate
uv run python src/padaria_django/seeder.py
uv run python src/padaria_django/manage.py runserver
```

</details>

<details>
    <summary>Com python padrão</summary>

#### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python src/padaria_django/manage.py migrate
python src/padaria_django/seeder.py
python src/padaria_django/manage.py runserver
```

#### Windows (PowerShell)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python src/padaria_django/manage.py migrate
python src/padaria_django/seeder.py
python src/padaria_django/manage.py runserver
```

#### Windows (CMD)

```cmd
python -m venv .venv
.venv\Scripts\activate.bat
pip install -r requirements.txt
copy .env.example .env
python src/padaria_django/manage.py migrate
python src/padaria_django/seeder.py
python src/padaria_django/manage.py runserver
```

</details>

### Executar somente a documentação

Com UV (Linux, macOS e Windows):

```bash
uv run mkdocs serve --dev-addr 127.0.0.1:8001
```

Com Python/pip, ative o ambiente virtual antes de iniciar o servidor:

```bash
# Linux / macOS
source .venv/bin/activate
python -m mkdocs serve --dev-addr 127.0.0.1:8001
```

```powershell
# Windows (PowerShell)
.venv\Scripts\Activate.ps1
python -m mkdocs serve --dev-addr 127.0.0.1:8001
```

```cmd
:: Windows (CMD)
.venv\Scripts\activate.bat
python -m mkdocs serve --dev-addr 127.0.0.1:8001
```

<br>

A aplicação estará disponível em `http://127.0.0.1:8000/`, o painel administrativo
em `http://127.0.0.1:8000/admin/` e a documentação em `http://127.0.0.1:8000/docs/`.
Ao executar somente a documentação, ela estará em `http://127.0.0.1:8001/`.

### Testes automatizados

Na raiz do projeto, execute a suíte de testes do Django:

```bash
uv run python src/padaria_django/manage.py test
```

Para executar somente os testes da aplicação de pedidos:

```bash
uv run python src/padaria_django/manage.py test pedidos
```

Os testes atuais cobrem o limite do carrinho pelo estoque, o checkout com retirada,
a atualização do estoque e código de retirada, além do bloqueio de avaliações para
pedidos não finalizados. Mais detalhes estão em
[Testes Automatizados](./docs/read/testes.md).

### Usuários de demonstração

| Usuário | Senha | Perfil |
| --- | --- | --- |
| `maria` | `admin123` | Diretora / superusuário |
| `balcao` | `balcao123` | Equipe operacional |
| `joao_silva` | `cliente123` | Cliente |

Altere ou remova essas credenciais antes de publicar o sistema.

## Tecnologias Utilizadas

- **Backend:** Python 3.14, Django 6.1
- **Gerenciamento de Dependências:** `uv`
- **Banco de Dados:** SQLite
- **Frontend:** HTML5, Bootstrap 5, Bootstrap Icons, JavaScript Vanilla (`Fetch API`)

---

## Estrutura do Projeto

```shell
.
├── docs/                       # Documentação técnica e manuais de uso
│   ├── assets/                 # Imagens e diagramas
│   └── read/
│       └── primeiros-passos/   # Guias de instalação e configuração
├── src/
│   └── padaria_django/
│       ├── apps/
│       │   ├── core/           # Página inicial e Radar de Fornadas
│       │   ├── usuarios/       # Autenticação, perfil e endereços
│       │   ├── catalogo/       # Categorias, produtos e controle de fornadas
│       │   └── pedidos/        # Carrinho em sessão, checkout, histórico e avaliações
│       ├── config/             # Configurações centrais (settings, urls, wsgi)
│       ├── media/              # Uploads de imagens dos produtos
│       ├── static/             # Arquivos estáticos
│       ├── templates/          # Templates HTML (cliente e painel admin customizado)
│       ├── manage.py
│       └── seeder.py           # Script de população inicial do banco de dados
├── pyproject.toml
└── uv.lock
```

---

## 👥 Desenvolvedor

<div align="center">
  <a href="https://github.com">
    <img style="border-radius: 50%;" src="https://avatars.githubusercontent.com/u/58451132?v=4" width="110px;" alt="Foto de Perfil"/>
  </a>
  <br />
  <sub><b>J.Felipe</b></sub>
  <br />
  <sub>Desenvolvedor do Projeto</sub>
  <br /><br />

  [![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/JorgeLineZin)
  [![GitLab](https://img.shields.io/badge/GitLab-330F63?style=for-the-badge&logo=gitlab&logoColor=whitehttps://shields.io)](https://gitlab.com/ylippe)
</div>

---

## Licença

Esse projeto está sob licença. Veja o arquivo [Licença](LICENSE) para mais detalhes.
