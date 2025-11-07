import psycopg2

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
    print("Tentando conectar...")
    # substitua pelos valores reais para testar
    conn = criar_conexao_postgres('localhost', 'seubanco', 'seuusuario', 'suasenha', '5432')

    if conn:
        print("Conexão FEITA COM SUCESSO")
        conn.close()
    else:
        print("Conexão FALHOU")