from produtos import Produtos
from clientes import Clientes

def menu():
    opcao = 0
    prod = Produtos()
    cli = Clientes()

    while opcao !=10:

        try:
            print("\n====== ARMAZÉM ======")
            print("1 - Cadastrar Produto")
            print("2 - Cadastrar Cliente")
            print("3 - Listar Produtos")
            print("4 - Listar Clientes")
            print("5 - Buscar Produto Pelo ID")
            print("6 - Listar Cliente Pelo ID")
            print("7 - Atualizar Preço do Produto")
            print("8 - Atualizar Estoque do Produto")
            print("9 - Excluir Produto")
            print("10 - Sair")
            print("===================")
            opcao = int(input("Escolha uma opção: "))

            match opcao:

                case 1:
                    print("===== Cadastrar Produto =====")
                    prod.cadastrar_produtos()

                case 2:
                    print("===== Cadastrar Cliente =====")
                    cli.cadastrar_cliente()

                case 3:
                    print("===== Listar Produtos =====")
                    prod.listar_produtos()

                case 4:                                   
                    print("===== Listar Clientes =====")
                    cli.listar_clientes()

                case 5:
                    print("===== Buscar Produto Pelo ID =====")
                    prod.buscar_por_id()

                case 6:                                   
                    print("===== Buscar Cliente Pelo ID =====")
                    cli.buscar_cliente_por_id() 

                case 7:
                    print("===== Atualizar Preço do Produto =====")
                    prod.atualizar_preco()

                case 8:
                    print("===== Atualizar Estoque do Produto =====")
                    prod.atualizar_estoque()

                case 9:
                    print("===Excluir Produto===")
                    prod.excluir_produto()

                case 10:
                    print("Saindo...")

                case _:
                    print("Opção inválida")

        except ValueError:
            print("Opção inválida, tente novamente")
menu()