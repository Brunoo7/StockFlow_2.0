from produtos import Produtos
from clientes import Clientes

def menu():
    opcao = 0
    prod = Produtos()
    cli = Clientes()

    while opcao !=0:

        try:
            print("\n====== ARMAZÉM ======")
            print("1 - Gerenciar Produtos")
            print("2 - Gerenciar Clientes")
            print("3 - Registrar Venda")
            print("4 - Consultar Vendas")
            print("5 - Relatórios")
            print("0 - Sair")
            print("===================")
            opcao = int(input("Escolha uma opção: "))

            match opcao:
                case 1:
                    while opcao !=0:
                        try:
                            print("===== Gerenciar Produtos =====")
                            print("1 - Cadastrar Produto")
                            print("2 - Listar Produtos")
                            print("3 - Buscar Produto Pelo ID")
                            print("4 - Atualizar Preço do Produto")
                            print("5 - Atualizar Estoque do Produto")
                            print("6 - Excluir Produto")
                            print("0 - Sair")
                            opcao_01 = int(input("Escolha uma opção: "))

                            match opcao_01:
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

                                case 0:
                                    print("Saindo...")

                                case _:
                                    print("Opção inválida")

                        except ValueError:
                            print("Opção inválida, tente novamemte")

                case 2:
                    while opcao !=0:
                        try:
                            print("===== Gerenciar Clientes =====")
                            print("1 - Cadastrar Cliente")
                            print("2 - Listar Clientes")
                            print("3 - Listar Cliente Pelo ID")
                            print("0 - Sair")
                            opcao_02 = int(input("Escolha uma opção: "))
                            match opcao_02:
                                case 1:
                                    print("===== Cadastrar Cliente =====")
                                    cli.cadastrar_cliente()

                                case 2:
                                    print("===== Listar Clientes =====")
                                    cli.listar_clientes()

                                case 3:
                                    print("===== Buscar Cliente Pelo ID =====")
                                    cli.buscar_cliente_por_id() 

                                case 0:
                                    print("Saindo...")

                                case _:
                                    print("Opção inválida")

                        except ValueError:
                            print("Opção inválida, tente novamente")
                case 3:
                    print("===== Registrar Venda =====")
                    prod.listar_produtos()

                case 4:                                   
                    print("===== Consultar Vendas =====")
                    cli.listar_clientes()

                case 5:
                    print("===== Relatórios =====")
                    prod.buscar_por_id()

                case 0:                                   
                    print("===== Sair =====")
                    print("Saindo...")

                case _:
                    print("Opção inválida")

        except ValueError:
            print("Opção inválida, tente novamente")
menu()