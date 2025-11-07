from db import criar_conexao_postgres
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET','POST'])
def index():
    return render_template('teste_conexao.html')

@app.route('/testar_conexao', methods=['GET', 'POST'])
def testar_conexao():
    mensagem = None
    if request.method == 'POST':
        user = request.form.get('user')
        password = request.form.get('password')
        host = request.form.get('host')
        port = request.form.get('port')
        database = request.form.get('database')

        conn = criar_conexao_postgres(host, database, user, password, port)
        if conn:
            mensagem = "Conexão bem-sucedida!"
            conn.close()
        else:
            mensagem = "Erro! Falha na conexão!"
    return render_template('teste_conexao.html', mensagem=mensagem)

if __name__ == "__main__":
    app.run(debug=True)