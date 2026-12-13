from database import conectar

class Clientes:

    def __init__(self, id=None, nome=None, email=None, cidade=None):
            self.id = id
            self.nome = nome
            self.email = email
            self.cidade = cidade