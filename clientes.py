from database import conectar

class Clientes:

    def __init__(self, id=None, nome=None, email=None, cidade=None):
            self.id = id
            self.nome = nome
            self.email = email
            self.cidade = cidade

    def cadastrar_cliente(self):
        conn = conectar()
        try:
            cursor = conn.cursor()

            print("===== Cadastrar Cliente =====")
            nome = input("Digite o nome do cliente: ")
            if not nome.strip():
                print("O cliente não pode ficar sem nome")
                return

            cursor.execute("""
                SELECT id FROM clientes
                WHERE nome = ? COLLATE NOCASE
                """, (nome,))

            cliente_existente = cursor.fetchone()

            if cliente_existente:
                 print("Esse cliente já está cadastrado!")
                 conn.close()
                 return

            email = input("Digite o email do cliente: ")
            if not email.strip():
                print("O email não pode ficar vazio!")
                return

            cidade = input("Digite a cidade do cliente: ")
            if not nome.strip():
                print("A cidade não pode ficar vazia!")
                return
            cursor.execute("""
                INSERT INTO clientes (nome, email, cidade)
                VALUES (?, ?, ?)
                """, (nome, email, cidade,))
        finally:
            conn.close()

    def listar_clientes(self):
        conn = conectar()
        try:
            cursor = conn.cursor()

            print("===== Clientes =====")

            cursor.execute("""
                SELECT * FROM clientes
                """)

            clientes = cursor.fetchall()

            for cliente in clientes:
                print(cliente)

        finally:
            conn.close()