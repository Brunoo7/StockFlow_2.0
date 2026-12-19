from database import conectar

class Produtos:

    def __init__(self, id=None, nome=None, preco=None, categoria=None, quantidade=None):
        self.id = id
        self.nome = nome
        self.preco = preco
        self.categoria = categoria
        self.quantidade = quantidade

    def cadastrar_produtos(self):
        conn = conectar()
        try:
            cursor = conn.cursor()

            print("===== Cadastrar Produto =====")
            nome = input("Digite o nome do produto: ")
            if not nome.strip():
                print("O nome não pode ficar vazio!")
                return

            cursor.execute("""
                SELECT id FROM produtos
                WHERE nome = ? COLLATE NOCASE
                """, (nome,))

            produto_existente = cursor.fetchone()

            if produto_existente:
                print("Esse produto já está cadastrado!")
                conn.close()
                return

            try:
                preco = float(input("Digite o preço do produto: "))

                if preco <= 0:
                    print("O preço tem que ser maior que zero ")
                    return

            except ValueError:
                print("Digite um preço válido!")
                return

            categoria = input("Digite a categoria do produto: ")
            if not categoria.strip():
                print("A categoria não pode ficar vazia!")
                return

            try:
                quantidade = int(input("Digite a quantidade disponível: "))

                if quantidade <= 0:
                    print("A quantidade tem que ser maior que zero!")
                    return
            except ValueError:
                print("Digite uma quantidade válida!")
                return

            cursor.execute("""
                INSERT INTO produtos (nome, preco, categoria, quantidade)
                VALUES (?, ?, ?, ?)
                """, (nome, preco, categoria, quantidade,))

            conn.commit()

            print("Produto cadastrado com sucesso!")

        finally:
            conn.close()

    def listar_produtos(self):
        conn = conectar()
        try:
            cursor = conn.cursor()

            print("===== Produtos =====")

            cursor.execute("""
                SELECT * FROM produtos
                """)

            produtos = cursor.fetchall()

            for produto in produtos:
                print(produto)

        finally:
            conn.close()

    def buscar_por_id(self):
        conn = conectar()
        try:
            cursor = conn.cursor()

            print("===== Busca por ID =====")
            try:
                id_produto = int(input("Digite o ID do produto que quer buscar: "))

                if not id_produto:
                    print("Digite um ID para continuar!")
                    return

            except ValueError:
                print("Digite um ID válido!")
                return

            cursor.execute("""
                SELECT * FROM produtos
                WHERE id = ?
                """, (id_produto,))

            produto = cursor.fetchone()

            if produto:
                produto = Produtos(*produto)

                print(f"""
                ID: {produto.id}
                Nome: {produto.nome}
                Preço: R$ {produto.preco:.2f}
                Categoria: {produto.categoria}
                Quantidade: {produto.quantidade}
                """)
            else:
                print("Produto não encontrado.")

        finally:
            conn.close()

    def atualizar_preco(self):
        conn = conectar()
        try:
            cursor = conn.cursor()

            print("===== Atualizar Preço =====")
            try:
                id = int(input("Digite o ID do produto que quer atualizar o preço: "))

                if not id:
                    print("Digite um ID para continuar!")
                    return

            except ValueError:
                print("Digite um ID válido!")
                return

            cursor.execute("""
                SELECT id FROM produtos
                WHERE id = ?
                """, (id,))

            id_existente = cursor.fetchone()

            if not id_existente:
                print("ID não encontrado")
                conn.close()
                return

            try:    
                preco = float(input("Digite o novo preço: "))

                if preco <= 0:
                    print("O preço tem q ser maior que zero!")
                    return

            except ValueError:
                print("Digite um preço válido!")
                return

            cursor.execute("""
                UPDATE produtos SET preco = ?
                WHERE id = ?
                """, (preco, id))

            conn.commit()

            print("Preço atualizado com sucesso!")

        finally:
            conn.close()

    def atualizar_estoque(self):
        conn = conectar()
        try:
            cursor = conn.cursor()

            print("===== Atualizar Estoque =====")
            try:
                id = int(input("Digite o ID do produto que quer atualizar o estoque: "))

                if not id:
                    print("Digite um ID para continuar!")
                    return

            except ValueError:
                print("Digite um ID válido!")
                return

            cursor.execute("""
                SELECT id FROM produtos
                WHERE id = ?
                """, (id,))

            id_existente = cursor.fetchone()

            if not id_existente:
                print("ID não encontrado")
                conn.close()
                return
            try:
                estoque = int(input("Digite o novo estoque: "))

                if estoque < 0:
                    print("O estoque não pode ser zero!")
                    return

            except ValueError:
                print("Digite um estoque válido!")
                return

            cursor.execute("""
                UPDATE produtos SET quantidade = ?
                WHERE id = ?
                """, (estoque, id))

            conn.commit()

            print("Estoque atualizado com sucesso!")

        finally:
            conn.close()

    def excluir_produto(self):
        conn = conectar()
        try:
            cursor = conn.cursor()

            print("===== Excluir Produto =====")
            try:
                id = int(input("Digite o ID do produto que quer atualizar o estoque: "))

                if not id:
                    print("Digite um ID para continuar!")
                    return

            except ValueError:
                print("Digite um ID válido")
                return

            cursor.execute("""
                SELECT id FROM produtos
                WHERE id = ?
                """, (id,))

            produto_existente = cursor.fetchone()

            if not produto_existente:
                print("Produto não encontrado!")
                conn.close()
                return

            cursor.execute("""                      
                DELETE FROM produtos
                WHERE id = ?                        
                """, (id,))    

            conn.commit()            

            print("Produto Excluido!")

        finally:
            conn.close()

    def valor_total(self):
        conn = conectar()
        try:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT SUM(produtos.preco * produtos.quantidade) AS total
                FROM produtos
                """)

            valor = cursor.fetchone()[0]

            if valor is None:
                valor = 0

            print(f"O valor total do estoque é: {valor:.2f}")
            
        finally:
            conn.close()

    def menos_unidades(self):
        conn = conectar()
        try:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT produtos.nome, produtos.quantidade
                FROM produtos
                WHERE quantidade < 10
                """)

            produtos = cursor.fetchall()

            if not produtos:
                print("Nenhum produto com estoque baixo.")
                return

            for produto in produtos:
                print(f"Produto: {produto[0]} | Quantidade: {produto[1]}")
        finally:
            conn.close()