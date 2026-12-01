

from conexao import conectar
import bcrypt


def cadastrar_usuario():
    conexao = conectar()
    cursor = conexao.cursor()

    nome = input("Digite seu nome: ")
    email = input("Digite seu e-mail: ")
    senha = input("Digite sua senha: ")

    senha_bytes = senha.encode("utf-8")

    senha_hash = bcrypt.hashpw(
        senha_bytes,
        bcrypt.gensalt()
    )

    sql = """
        INSERT INTO usuarios (nome, email, senha_hash)
        VALUES (%s, %s, %s)
    """

    cursor.execute(
        sql,
        (nome, email, senha_hash.decode("utf-8"))
    )

    conexao.commit()

    print("\nUsuário cadastrado com sucesso!")

    cursor.close()
    conexao.close()


def fazer_login():
    conexao = conectar()
    cursor = conexao.cursor()

    email = input("Digite seu e-mail: ")
    senha = input("Digite sua senha: ")

    cursor.execute(
        "SELECT id, nome, senha_hash FROM usuarios WHERE email = %s",
        (email,)
    )

    usuario = cursor.fetchone()

    if usuario:
        senha_bytes = senha.encode("utf-8")
        hash_bytes = usuario[2].encode("utf-8")

        if bcrypt.checkpw(senha_bytes, hash_bytes):
            print(f"\nBem-vindo, {usuario[1]}!")

            cursor.close()
            conexao.close()

            return usuario[0]

    print("\nE-mail ou senha incorretos.")

    cursor.close()
    conexao.close()

    return None


# TESTE DO LOGIN
fazer_login()


