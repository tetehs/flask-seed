# flask-seed

Idiomas: [English](README.md) | Português (BR)

Estrutura simples para iniciar projetos Flask organizados com HTML, CSS e, se quiser, JS.

## Estrutura de pastas

```text
.
├── app.py              # Iniciador da aplicação (sempre enxuto)
├── sql.py              # Conexão e helpers de banco de dados (SQLite)
├── routes/             # Rotas separadas em Blueprints
│   ├── __init__.py
│   └── main.py
├── templates/          # Telas em HTML (Jinja2)
│   ├── base.html
│   └── index.html
├── static/             # Front-end: CSS, JS, imagens e ícones
│   ├── css/style.css
│   ├── js/main.js
│   ├── img/
│   └── icons/
├── requirements.txt    # Bibliotecas básicas do projeto
├── .env.example        # Modelo de variáveis de ambiente
├── .env                # Chaves, senhas, IPs e dados sensíveis (não versionar)
└── .gitignore          # Ignora .env, venv, cache e arquivos locais
```

## Regras do projeto

- **`app.py`**: deve ser sempre apenas o iniciador — nunca entupir de linhas nem sobrecarregar. Aqui só carrega o `.env`, cria a app e registra os blueprints de `routes/`.
- **`routes/`**: concentra as outras rotas do projeto (Blueprints), que são registradas no `app.py`. Se quiser renomear a pasta para o nome do projeto, use **uma palavra só, minúscula, sem espaços e sem `.py`** (ex.: `loja/`). Evite o nome `instance`, porque o Flask reserva `instance/` para arquivos locais e banco de dados.
- **`sql.py`**: centraliza a conexão com o banco de dados. O SQLite é salvo por padrão em `instance/app.db` (ou no caminho definido em `DATABASE_PATH`).
- **`static/`**: onde vai toda a configuração de front-end (`css/`, `js/`, `img/`, `icons/`, etc.).
- **`templates/`**: onde vão as telas em HTML.
- **`requirements.txt`**: bibliotecas básicas do Flask.
- **`.env`**: básico para chaves, senhas, IPs e dados sensíveis. Sempre copie o `.env.example` para `.env` e nunca suba o `.env` para o Git.

## Como usar

1. Copie esta pasta para o novo projeto.
2. Crie e ative o ambiente virtual:
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```
3. Instale as dependências:
   ```powershell
   pip install -r requirements.txt
   ```
4. Configure o `.env` (use o `.env.example` como base).
5. Rode o projeto:
   ```powershell
   python app.py
   ```
