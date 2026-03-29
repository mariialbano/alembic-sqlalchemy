# Alembic + SQLAlchemy

Projeto de estudo com [uv](https://docs.astral.sh/uv/) para gerenciar dependências Python, [SQLAlchemy 2.0](https://www.sqlalchemy.org/) com modelos declarativos e [Alembic](https://alembic.sqlalchemy.org/) para migrações em SQLite. Inclui scripts de exemplo gerados com [sqlacodegen](https://github.com/agronholm/sqlacodegen).

## Pré-requisitos

- **Python 3.14** (o projeto declara `requires-python = ">=3.14"` no `pyproject.toml`; a versão esperada está em `.python-version`)
- **[uv](https://docs.astral.sh/uv/getting-started/installation/)** instalado (recomendado para criar o ambiente e instalar dependências)

## Instalação

```bash
uv sync
```

Isso cria/atualiza o ambiente virtual (`.venv`) e instala as dependências listadas no `pyproject.toml`:

- `sqlalchemy`
- `alembic`
- `sqlacodegen`

## Executar o exemplo principal

```bash
uv run python main.py
```

Saída esperada: `Hello from python-uv-test!`

## Banco de dados e modelos

- **URL padrão do Alembic:** SQLite em `./teste_migrations.db` (configurada em `alembic.ini`, chave `sqlalchemy.url`).
- **Modelos:** `models.py` define `Base` e a tabela `pessoa` (`id`, `name`, `senha`).
- **`alembic/env.py`** importa `Base.metadata` de `models.py` e usa `compare_type=True` (e `render_as_batch=True` no modo online) para autogenerate e alterações de esquema mais previsíveis.

### Migrações (Alembic)

Comandos usuais (sempre com o terminal em `Alembic_SQLAlchemy`):

| Ação | Comando |
|------|---------|
| Aplicar migrações | `uv run alembic upgrade head` |
| Reverter uma revisão | `uv run alembic downgrade -1` |
| Gerar revisão a partir dos modelos | `uv run alembic revision --autogenerate -m "descrição"` |
| Ver histórico | `uv run alembic history` |
| Ver revisão atual | `uv run alembic current` |

Já existem revisões em `alembic/versions/`:

- `8b1fbf94150b` — cria a tabela `pessoa` (`id`, `name`)
- `1f0fa442e859` — adiciona a coluna `senha`

Após clonar o repositório **Estudos** em outra máquina, entre em `Alembic_SQLAlchemy`, rode `uv sync` e depois `uv run alembic upgrade head` para recriar o esquema no SQLite local (o arquivo `teste_migrations.db` será criado se não existir).

### sqlacodegen (referência)

Nesta pasta há arquivos de exemplo de saída/estilo do gerador:

- `sqlacodegen_tables.py` — estilo `tables`
- `sqlacodgen_dataclasses.py`, `sqlacodgen_declarative.py` — outros estilos (nomes com typo em `sqlacodgen`); o modelo “oficial” do fluxo Alembic neste repo é `models.py`.

Para regenerar a partir de um banco existente (ajuste a URL):

```bash
uv run sqlacodegen sqlite:///./teste_migrations.db --out models_gerado.py
```

Consulte a documentação do pacote para opções (`--generator`, etc.).

### `xpto.sql`

Arquivo auxiliar com SQL de exemplo (ex.: downgrade manual); não é necessário para rodar o app ou o Alembic se você usar apenas as migrações.

## Estrutura (dentro de `Alembic_SQLAlchemy`)

```
Alembic_SQLAlchemy/
├── main.py                 # Entrada simples (hello world)
├── models.py               # Base SQLAlchemy e modelo Pessoa
├── pyproject.toml          # Projeto e dependências (uv)
├── uv.lock                 # Lock file do uv
├── alembic.ini             # Configuração do Alembic (URL do SQLite)
├── alembic/
│   ├── env.py              # Contexto das migrações + metadata dos models
│   └── versions/           # Scripts de revisão
├── sqlacodegen_*.py        # Exemplos sqlacodegen
├── xpto.sql                # SQL de exemplo
└── teste_migrations.db     # SQLite local (gerado após migrações)
```

## Repositório no GitHub

Este material faz parte do repositório monolítico **Estudos**; instruções de `git clone`, `remote` e `push` estão no README da raiz desse repositório.

**Boas práticas opcionais**

- **Não versionar** o banco local e caches: considere adicionar ao `.gitignore` entradas como `*.db`, `xpto.sql` (se for só lixo local), conforme sua política.
- **Segurança:** não commite senhas reais em `models.py`, migrations ou dumps; use variáveis de ambiente em projetos reais.
- Atualize `description` em `pyproject.toml` e este README quando o propósito do projeto ficar definido.

## Licença

Não especificada neste repositório; adicione um arquivo `LICENSE` no GitHub se quiser deixar os termos de uso claros.
