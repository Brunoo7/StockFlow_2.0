from database import conectar

class Vendas:
    def __init__(self, id=None, cliente_id=None, produto_id=None, quantidade=None, data_venda=None):
        self.id = id
        self.cliente_id = cliente_id
        self.produto_id = produto_id
        self.quantidade = quantidade
        self.data_venda = data_venda