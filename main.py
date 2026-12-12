from produtos import Produtos

def menu():
    opcao = 0
    prod = Produtos()

    while opcao !=7:

        try:
            print("\n====== ARMAZÉM ======")
            print("1 - Cadastrar Produto")
            print("2 - Listar Produtos")
            print("3 - Buscar Produto Pelo ID")
            print("4 - Atualizar Preço do Produto")
            print("5 - Atualizar Estoque do Produto")
            print("6 - Excluir Produto")
            print("7 - Sair")
            print("===================")
            opcao = int(input("Escolha uma opção: "))

            match opcao:

                case 1:
                    print("===== Cadastrar Produto =====")
                    prod.cadastrar_produtos()

                case 2:
                    print("===== Listar Produtos =====")
                    prod.listar_produtos()

                case 3:
                    print("===== Buscar Produto Pelo ID =====")
                    prod.buscar_por_id()

                case 4:
                    print("===== Atualizar Preço do Produto =====")
                    prod.atualizar_preco()

                case 5:
                    print("===== Atualizar Estoque do Produto =====")
                    prod.atualizar_estoque()

                case 6:
                    print("===Excluir Produto===")
                    prod.excluir_produto()

                case 7:
                    print("Saindo...")

                case _:
                    print("Opção inválida")

        except ValueError:
            print("Opção inválida, tente novamente")
menu()