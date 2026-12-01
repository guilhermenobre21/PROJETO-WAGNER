
from conexao import conectar


def cadastrar_produto(usuario_id):
    conexao = conectar()
    cursor = conexao.cursor()

    nome = input("Digite o nome do produto: ")
    descricao = input("Digite a descrição: ")
    quantidade = int(input("Digite a quantidade: "))
    preco = float(input("Digite o preço: "))

    sql = """
        INSERT INTO produtos
        (nome, descricao, quantidade, preco, usuario_id)
        VALUES (%s, %s, %s, %s, %s)
    """

    cursor.execute(sql, (nome, descricao, quantidade, preco, usuario_id))

    conexao.commit()

    print("\nProduto cadastrado com sucesso!")

    cursor.close()
    conexao.close()


def listar_produtos(usuario_id):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT id, nome, quantidade, preco
        FROM produtos
        WHERE usuario_id = %s
        ORDER BY nome ASC
    """, (usuario_id,))

    produtos = cursor.fetchall()

    print("\n===== LISTA DE PRODUTOS =====")

    for produto in produtos:
        print(f"""
ID: {produto[0]}
Nome: {produto[1]}
Quantidade: {produto[2]}
Preço: R$ {produto[3]}
----------------------------
""")

    cursor.close()
    conexao.close()


def pesquisar_produto(usuario_id):
    conexao = conectar()
    cursor = conexao.cursor()

    termo = input("Digite o nome ou parte do nome do produto: ")

    sql = """
        SELECT id, nome, quantidade, preco
        FROM produtos
        WHERE nome LIKE %s
        AND usuario_id = %s
        ORDER BY nome ASC
    """

    cursor.execute(sql, (f"%{termo}%", usuario_id))

    produtos = cursor.fetchall()

    if produtos:
        print("\n===== RESULTADO DA PESQUISA =====")

        for produto in produtos:
            print(f"""
ID: {produto[0]}
Nome: {produto[1]}
Quantidade: {produto[2]}
Preço: R$ {produto[3]}
----------------------------
""")
    else:
        print("\nNenhum produto encontrado.")

    cursor.close()
    conexao.close()


def atualizar_produto(usuario_id):
    conexao = conectar()
    cursor = conexao.cursor()

    id_produto = int(input("Digite o ID do produto que deseja atualizar: "))

    nome = input("Digite o novo nome: ")
    descricao = input("Digite a nova descrição: ")
    quantidade = int(input("Digite a nova quantidade: "))
    preco = float(input("Digite o novo preço: "))

    sql = """
        UPDATE produtos
        SET nome = %s,
            descricao = %s,
            quantidade = %s,
            preco = %s
        WHERE id = %s AND usuario_id = %s
    """

    cursor.execute(
        sql,
        (nome, descricao, quantidade, preco, id_produto, usuario_id)
    )

    conexao.commit()

    if cursor.rowcount > 0:
        print("\nProduto atualizado com sucesso!")
    else:
        print("\nNenhum produto encontrado com esse ID.")

    cursor.close()
    conexao.close()


def excluir_produto(usuario_id):
    conexao = conectar()
    cursor = conexao.cursor()

    id_produto = int(input("Digite o ID do produto que deseja excluir: "))

    cursor.execute(
        "DELETE FROM produtos WHERE id = %s AND usuario_id = %s",
        (id_produto, usuario_id)
    )

    conexao.commit()

    if cursor.rowcount > 0:
        print("\nProduto excluído com sucesso!")
    else:
        print("\nNenhum produto encontrado com esse ID.")

    cursor.close()
    conexao.close()

def listar_produtos_com_responsavel(usuario_id):
    conexao = conectar()
    cursor = conexao.cursor()

    sql = """
        SELECT
            produtos.id,
            produtos.nome,
            produtos.quantidade,
            produtos.preco,
            usuarios.nome
        FROM produtos
        INNER JOIN usuarios
        ON produtos.usuario_id = usuarios.id
        WHERE produtos.usuario_id = %s
        ORDER BY produtos.nome ASC
    """

    cursor.execute(sql, (usuario_id,))

    produtos = cursor.fetchall()

    print("\n===== PRODUTOS E RESPONSÁVEIS =====")

    for produto in produtos:
        print(f"""
ID: {produto[0]}
Produto: {produto[1]}
Quantidade: {produto[2]}
Preço: R$ {produto[3]}
Responsável: {produto[4]}
----------------------------
""")

    cursor.close()
    conexao.close()






