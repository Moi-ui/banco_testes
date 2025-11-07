# Projeto: Teste de Conexão PostgreSQL (Flask)

## Visão geral
Projeto simples em Flask para testar conexão com um banco PostgreSQL via formulário web. Recebe usuário, senha, host, porta e nome do banco e tenta abrir uma conexão usando psycopg2. Exibe mensagem de sucesso ou falha.

## Pré-requisitos
- Python 3.8+ instalado (Windows).
- Git (opcional).
- Acesso ao servidor PostgreSQL (ou container) para testar a conexão.

## Preparação do ambiente
1. criar e ativar virtualenv:
   ```
   python -m venv .venv
   .\.venv\Scripts\activate.bat
   
   ```

3. instalar dependências:
   ```powershell
   pip install --upgrade pip
   pip install flask psycopg2-binary
   ```
   Observação: `psycopg2-binary` é mais fácil para desenvolvimento em Windows. Em produção, prefira `psycopg2` compilado.

## Executar a aplicação
1. com o venv ativado:
   ```powershell
   python app.py
   ```
2. abrir no navegador:
   ```
   http://127.0.0.1:5000/
   ```

## Estrutura de arquivos (resumida)
- app.py — aplicação Flask, rotas e manipulação do formulário.
- db.py — função de criação de conexão com PostgreSQL.
- templates/teste_conexao.html — formulário HTML.
- static/style.css — estilos (opcional).
- README.md — este arquivo.

## Explicação detalhada dos arquivos e funções

### db.py
Função principal:
- `def criar_conexao_postgres(host, database, user, password, port):`
  - Parâmetros:
    - host (str): endereço do servidor (ex.: 'localhost' ou IP).
    - database (str): nome do banco de dados a conectar.
    - user (str): usuário do banco.
    - password (str): senha do usuário.
    - port (str|int): porta do PostgreSQL (ex.: '5432' ou 5432).
  - Comportamento:
    - Tenta abrir `psycopg2.connect(...)` com os parâmetros informados.
    - Em sucesso: retorna o objeto `connection` do psycopg2.
    - Em falha (exceção): imprime a mensagem de erro no console e retorna `None`.
  - Observações:
    - Quem chama deve fechar a conexão (`conn.close()`).
    - Tratar `port` como inteiro é opcional; psycopg2 aceita string, mas validar entrada é recomendado.

### app.py
Rotas:
- `@app.route('/', methods=['GET','POST'])`
  - Renderiza o formulário (index).
- `@app.route('/testar_conexao', methods=['GET', 'POST'])`
  - Quando `request.method == 'POST'` lê os campos do formulário e chama `criar_conexao_postgres`.
  - Campos lidos (devem corresponder aos `name` dos inputs no HTML):
    - `user`, `password`, `host`, `port`, `database`
  - Fluxo:
    - Se `criar_conexao_postgres` retornar conexão válida: define mensagem sucessso e fecha conexão.
    - Caso contrário: define mensagem de erro.
  - Renderiza `teste_conexao.html` passando `mensagem` (para exibir feedback ao usuário).

Recomendações de melhoria:
- Fazer validação mínima antes de tentar conectar (ex.: `database` e `user` não vazios).
- Usar `.strip()` para remover espaços em excesso ao ler `request.form`:
  ```python
  user = request.form.get('user', '').strip()
  ```
- Evitar expor credenciais no código. Para testes, usar variáveis de ambiente:
  ```python
  import os
  user = os.environ.get('DB_USER')
  ```
- Tratamento de exceções mais rico: retornar mensagens amigáveis sem vazar segredos.

### templates/teste_conexao.html
- Contém o formulário com inputs `name="user"`, `name="password"`, `name="host"`, `name="port"`, `name="database"`.
- `{{ mensagem }}` é exibida se definida pelo Flask.
- Atenção: labels devem ter `for` correspondendo aos `id` dos inputs.


## Conclusão
Eu tentei deixar o projeto bem simples: um formulário → leitura dos campos → tentativa de conexão → resposta. As funções e variáveis foram pensadas para permitir testes manuais rápidos.