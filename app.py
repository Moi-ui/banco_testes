from flask import Flask, render_template, request, jsonify
import psycopg2

# Função para criar conexão com PostgreSQL

def criar_conexao_postgres(host, database, user, password, port):
    try:
        conn = psycopg2.connect(
            host=host,
            database=database,
            user=user,
            password=password,
            port=port
        )
        return conn
    except Exception as e:
        print(f":( Erro ao conectar ao banco de dados: {e}")
        return None

if __name__ == "__main__":
# Flask App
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
    
    @app.route('/db_info')
    def db_info():
        return jsonify({
            "host": "localhost",
            "port": 5432,
            "database": "meu_banco",
            "user": "meu_usuario"
        })
    app.run(debug=True)