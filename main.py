

from usuarios import cadastrar_usuario, fazer_login

from produtos import (
    cadastrar_produto,
    listar_produtos,
    pesquisar_produto,
    atualizar_produto,
    listar_produtos_com_responsavel,
    excluir_produto
)


def menu_principal(usuario_id):
    while True:
        print("\n===== SISTEMA DE ESTOQUE =====")
        print("1 - Cadastrar produto")
        print("2 - Listar produtos")
        print("3 - Atualizar produto")
        print("4 - Excluir produto")
        print("5 - Pesquisar produto")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_produto(usuario_id)

        elif opcao == "2":
            listar_produtos(usuario_id)

        elif opcao == "3":
            atualizar_produto(usuario_id)

        elif opcao == "4":
            excluir_produto(usuario_id)

        elif opcao == "5":
            pesquisar_produto(usuario_id)
        elif opcao == "6":
         listar_produtos_com_responsavel(usuario_id)

        elif opcao == "0":
            print("Saindo do sistema...")
            break

        else:
            print("Opção inválida!")


def iniciar_sistema():
    while True:
        print("\n===== BEM-VINDO AO SISTEMA =====")
        print("1 - Cadastrar usuário")
        print("2 - Fazer login")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_usuario()

        elif opcao == "2":
            usuario_id = fazer_login()

            if usuario_id is not None:
                menu_principal(usuario_id)

        elif opcao == "0":
            print("Encerrando o sistema...")
            break

        else:
            print("Opção inválida!")


iniciar_sistema()

