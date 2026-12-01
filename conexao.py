
import psycopg2


def conectar():
    conexao = psycopg2.connect(
        host="localhost",
        port="5432",
        dbname="sistema_estoque",
        user="postgres",
        password="1234"
    )

    return conexao
