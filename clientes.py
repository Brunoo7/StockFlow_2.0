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
                return

            email = input("Digite o email do cliente: ")
            if not email.strip():
                print("O email não pode ficar vazio!")
                return

            cidade = input("Digite a cidade do cliente: ")
            if not cidade.strip():
                print("A cidade não pode ficar vazia!")
                return
            
            cursor.execute("""
                INSERT INTO clientes (nome, email, cidade)
                VALUES (?, ?, ?)
                """, (nome, email, cidade,))

            conn.commit()
            
            print("Produto cadastrado com sucesso!")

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

    def buscar_cliente_por_id(self):
            conn = conectar()
            try:
                cursor = conn.cursor()

                print("===== Busca Cliente por ID =====")
                try:
                    id_cliente = int(input("Digite o ID do cliente que quer buscar: "))

                    if not id_cliente:
                        print("Digite um ID para continuar!")
                        return

                except ValueError:
                    print("Digite um ID válido!")
                    return

                cursor.execute("""
                    SELECT * FROM clientes
                    WHERE id = ?
                    """, (id_cliente,))

                cliente = cursor.fetchone()

                if cliente:
                    cliente = Clientes(*cliente)

                    print(f"""
                    ID: {cliente.id}
                    Nome: {cliente.nome}
                    Email: {cliente.email}
                    Cidade: {cliente.cidade}
                    """)
                else:
                    print("Cliente não encontrado.")

            finally:
                conn.close()