from database import conectar
from datetime import datetime

class Vendas:
    def __init__(self, id=None, cliente_id=None, produto_id=None, quantidade=None, data_venda=None):
        self.id = id
        self.cliente_id = cliente_id
        self.produto_id = produto_id
        self.quantidade = quantidade
        self.data_venda = data_venda

    def registrar_venda(self):
        conn = conectar()
        try:
            cursor = conn.cursor()

            print("===== Registrar Venda =====")
            try:
                id_cliente = int(input("Digite o ID do cliente que comprou: "))
                if not id_cliente:
                    print("Digite um ID para continuar!")
                    return

                cursor.execute("""
                    SELECT id FROM clientes
                    WHERE id = ?
                    """, (id_cliente,))

                id_existente = cursor.fetchone()

                if not id_existente:
                    print("ID não encontrado, tente novamente!")
                    return

                id_produto = int(input("Digite o ID do produto vendido: "))
                if not id_produto:
                    print("Digite um ID para continuar!")
                    return

                cursor.execute("""
                    SELECT id FROM produtos
                    WHERE id = ?
                    """, (id_produto,))

                id_existente_02 = cursor.fetchone()

                if not id_existente_02:
                    print("ID não encontrado, tente novamente!")
                    return

            except ValueError:
                print("Digite um ID válido!")
                return

            try:
                quant = int(input("Digite quantas unidades foram vendidas: "))
                if quant <= 0:
                    print("Digite uma quantidade maior que zero!")
                    return

                cursor.execute("""
                    SELECT quantidade FROM produtos
                    WHERE id = ?
                    """, (id_produto,))

                quant_disponivel = cursor.fetchone()[0]

                if quant_disponivel < quant:
                    print("Estoque insuficiente!")
                    return
                
            except ValueError:
                print("Digite um valor válido!")
                return

            data = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            cursor.execute("""
                INSERT INTO vendas (cliente_id, produto_id, quantidade, data_venda)
                VALUES (?, ?, ?, ?)
                """, (id_cliente, id_produto, quant, data,))

            cursor.execute("""
                UPDATE produtos
                SET quantidade = quantidade - ?
                WHERE id = ?
                """, (quant, id_produto))

            conn.commit()

            print("Venda registrada com sucesso!")
        finally:
            conn.close()

    def listar_vendas(self):
        conn = conectar()

        try:
            cursor = conn.cursor()
            print("===== Vendas =====")

            cursor.execute("""
                SELECT * FROM vendas
                """)
            vendas = cursor.fetchall()

            for venda in vendas:
                print(venda)

        finally:
            conn.close()

    def consultar_venda_cliente(self):
        conn = conectar()
        try:
            cursor = conn.cursor()

            print("===== Consultar as vendas de um cliente =====")
            try:
                id_cliente = int(input("Digite o ID do cliente que quer buscar: "))
                if not id_cliente:
                    print("Digite um ID para continuar")
                    return

                cursor.execute("""
                    SELECT id FROM clientes
                    WHERE id = ?
                    """, (id_cliente,))

                id_existente = cursor.fetchone()

                if not id_existente:
                    print("ID não encontrado, tente novamente!")
                    return

            except ValueError:
                print("Digite um ID válido")
                return

            cursor.execute("""
                SELECT id FROM vendas
                WHERE cliente_id = ?
                """, (id_cliente,))

            vendas = cursor.fetchall()

            if not vendas:
                print("Este cliente ainda não possui vendas!")
                return

            for venda in vendas:
                print(venda)

        finally:
            conn.close()

    def faturamento_total(self):
        conn = conectar()
        try:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT SUM(vendas.quantidade * produtos.preco) AS total
                FROM vendas
                INNER JOIN produtos
                    ON vendas.produto_id = produtos.id
                """)

            total = cursor.fetchone()[0]

            if total is None:
                total = 0

            print(f"O faturamento total é de {total:.2f}")

        finally:
            conn.close()

    def faturamento_cliente(self):
        conn = conectar()
        try:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT clientes.nome, SUM(vendas.quantidade * produtos.preco) AS total
                FROM vendas
                INNER JOIN clientes
                    ON vendas.cliente_id = clientes.id
                INNER JOIN produtos
                    ON vendas.produto_id = produtos.id
                GROUP BY clientes.id
                ORDER BY total DESC
                """)

            clientes = cursor.fetchall()

            if not clientes:
                print("Nenhuma venda registrada.")
                return

            for cliente in clientes:
                print(f"Cliente: {cliente[0]} | Faturamento: {cliente[1]:.2f}")

        finally:
            conn.close()

    def produtos_mais_vendidos(self):
        conn = conectar()
        try:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT produtos.nome, vendas.produto_id, SUM(vendas.quantidade) AS total
                FROM vendas
                INNER JOIN produtos
                    ON vendas.produto_id = produtos.id
                GROUP BY produtos.id
                ORDER BY total DESC
                LIMIT 5
                """)

            produtos = cursor.fetchall()

            if not produtos:
                print("Sem vendas!")
                return

            for produto in produtos:
                print(f"Produto: {produto[0]} | Quantidade: {produto[2]:.2f}")

        finally:
            conn.close()

    def sem_compras(self):
        conn = conectar()
        try:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT clientes.nome, clientes.id
                FROM clientes
                LEFT JOIN vendas
                    ON clientes.id = vendas.cliente_id
                WHERE vendas.cliente_id IS NULL
                """)
            
            clientes = cursor.fetchall()

            if not clientes:
                print("Não há clientes sem compras")
                return

            for cliente in clientes:
                print(f"O cliente: {cliente[0]} não comprou nada ")

        finally:
            conn.close()