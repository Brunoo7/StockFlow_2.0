from produtos import Produtos
from clientes import Clientes
from vendas import Vendas

def menu():
    prod = Produtos()
    cli = Clientes()
    ven = Vendas()

    while True:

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
                    while True:
                        try:
                            print("===== Gerenciar Produtos =====")
                            print("1 - Cadastrar Produto")
                            print("2 - Listar Produtos")
                            print("3 - Buscar Produto Pelo ID")
                            print("4 - Atualizar Preço do Produto")
                            print("5 - Atualizar Estoque do Produto")
                            print("6 - Excluir Produto")
                            print("0 - Sair")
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

                                case 0:
                                    print("Saindo...")
                                    break

                                case _:
                                    print("Opção inválida")

                        except ValueError:
                            print("Opção inválida, tente novamemte")

                case 2:
                    while True:
                        try:
                            print("===== Gerenciar Clientes =====")
                            print("1 - Cadastrar Cliente")
                            print("2 - Listar Clientes")
                            print("3 - Listar Cliente Pelo ID")
                            print("0 - Sair")
                            opcao_01 = int(input("Escolha uma opção: "))
                            match opcao_01:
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
                                    break

                                case _:
                                    print("Opção inválida")

                        except ValueError:
                            print("Opção inválida, tente novamente")
                case 3:
                    try:
                        print("===== Registrar Venda =====")
                        ven.registrar_venda()

                    except ValueError:
                        print("Opção inválida, tente novamente")

                case 4:
                    while True:
                        try:    
                            print("===== Consultar Vendas =====")
                            print("1 - Listar Vendas")
                            print("2 - Consultar vendas de um cliente")
                            print("0 - Sair")
                            opcao_02 = int(input("Escolha uma opção"))
                            match opcao_02:
                                case 1:
                                    print("===== Listar Vendas =====")
                                    ven.listar_vendas()

                                case 2:
                                    print("===== Consultar Vendas De Um Cliente =====")
                                    ven.consultar_venda_cliente()

                                case 0:
                                    print("Saindo...")
                                    break

                                case _:
                                    print("Opção inválida")

                        except ValueError:
                            print("Opção inválida, tente novamente")

                case 5:
                    print("===== Relatórios =====")

                case 0:                                   
                    print("===== Sair =====")
                    print("Saindo...")
                    break

                case _:
                    print("Opção inválida")

        except ValueError:
            print("Opção inválida, tente novamente")
menu()