from database import conectar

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

    conn.commit()
    conn.close()

