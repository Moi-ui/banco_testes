import psycopg2
from urllib.parse import quote_plus

#Declaração das variáveis de conexão
DB_HOST = "localhost"
DB_NAME = "test_db"
DB_USER = "postgres"
DB_PASSWORD = "wcc@2023"
DB_PORT = "5432"

#Criptografia da senha de conexão
ENCODED_DB_PASSWORD = quote_plus(DB_PASSWORD)

#URL de conexão ao banco de dados
URL_DB_PASSWORD = f"postgresql://{DB_USER}:{ENCODED_DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

#Conexão ao banco de dados
def criar_conexao_postgres():
    try:
        conn = psycopg2.connect(
            host=DB_HOST,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
            port=DB_PORT
        )
    except Exception as e:
        print(f":( Erro ao conectar ao banco de dados:", e)
    return conn
    
if __name__ == "__main__":
    print("Tentando conectar...")
#With para garantir o fechamento da conexão
    active_conn = criar_conexao_postgres()

    if active_conn:
        print("Conexão FEITA COM SUCESSO")
        active_conn.close()

""" with conn:  
    with conn.cursor() as cur:
            #Um exemplo de criação de tabela :D
            cur.execute("CREATE TABLE IF NOT EXISTS users (id SERIAL PRIMARY KEY, name VARCHAR(100), age INT);")
            if cur.description:
                rows = cur.fetchall()
                for r in rows:
                    print(r)
            else:
                rows = []
            conn.commit()
            print("Tabela criada com sucesso!! :D")"""
#Fiz um pouquinho mais só pra testar mesmo :P