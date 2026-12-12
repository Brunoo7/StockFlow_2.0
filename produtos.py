from database import conectar

class Produtos:

    def __init__(self, id, nome, preco, categoria, quantidade):
        self.id = id
        self.nome = nome
        self.preco = preco
        self.categoria = categoria
        self.quantidade = quantidade

    def cadastrar_produtos(self):
        conn = conectar()
        cursor = conn.cursor()

        print("===== Cadastrar Produto =====")
        nome = input("Digite o nome do produto: ")
        preco = float(input("Digite o preço do produto: "))
        categoria = int(input("Digite a categoria do produto: "))
        quantidade = int(input("Digite a quantidade disponível: "))

        cursor.execute("""
            INSERT INTO produtos (nome, preco, categoria, quantidade)
            VALUES (?, ?, ?, ?)
            """, (nome, preco, categoria, quantidade))

        conn.commit()

        print("Produto cadastrado com sucesso!")

        conn.close()

    def listar_produtos(self):
        conn = conectar()
        cursor = conn.cursor()

        print("===== Produtos =====")

        cursor.execute("""
            SELECT * FROM produtos
            """)

        produtos = cursor.fetchall()

        for produto in produtos:
            print(produto)

        conn.close()

    def buscar_por_id(self):
        conn = conectar()
        cursor = conn.cursor()
    
        print("===== Busca por ID =====")
        id_produto = int(input("Digite o ID do produto que quer buscar: "))
    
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
    
        conn.close()
    
    def atualizar_preco(self):
        conn = conectar()     
        cursor = conn.cursor()

        print("===== Atualizar Preço =====")
        id = int(input("Digite o ID do produto que quer atualizar o preço: "))
        preco = float(input("Digite o novo preço: "))

        cursor.execute("""
            UPDATE produtos SET preco = ?
            WHERE id = ?
            """, (preco, id))

        conn.commit()

        print("Preço atualizado com sucesso!")

        conn.close()

    def atualizar_estoque(self):
        conn = conectar()     
        cursor = conn.cursor()

        print("===== Atualizar Estoque =====")
        id = int(input("Digite o ID do produto que quer atualizar o estoque: "))
        estoque = int(input("Digite o novo estoque: "))

        cursor.execute("""
            UPDATE produtos SET quantidade = ?
            WHERE id = ?
            """, (estoque, id))

        conn.commit()

        print("Estoque atualizado com sucesso!")

        conn.close()

    def excluir_produto(self):
        conn = conectar()     
        cursor = conn.cursor()

        print("===== Excluir Produto =====")
        id = int(input("Digite o ID do produto que quer atualizar o estoque: "))

        cursor.execute("""                      
            DELETE FROM produtos
            WHERE id = ?                        
            """, (id,))    
                    
        conn.commit()            

        print("Produto Excluido!")

        conn.close()                            