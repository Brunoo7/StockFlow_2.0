# StockFlow

Sistema de gerenciamento de estoque e vendas desenvolvido em Python e SQLite.

## Sobre o projeto

O StockFlow é um projeto de portfólio desenvolvido com o objetivo de aplicar conhecimentos de programação orientada a objetos, manipulação de bancos de dados relacionais e operações CRUD.

O sistema permite gerenciar produtos, clientes e vendas, além de fornecer informações sobre o estoque e o desempenho comercial.

## Tecnologias utilizadas

- **Python** – Linguagem principal.
- **SQLite** – Banco de dados relacional.
- **sqlite3** – Biblioteca para integração entre Python e SQLite.

## Funcionalidades

### Produtos
- [x] Cadastro de produtos.
- [x] Listagem de produtos.
- [x] Busca por ID.
- [x] Atualização de preços.
- [x] Atualização de estoque.
- [x] Exclusão de produtos.
- [x] Validação de dados.
- [x] Verificação de produtos duplicados.

### Clientes
- [ ] Cadastro de clientes.
- [ ] Listagem de clientes.
- [ ] Busca por ID.

### Vendas
- [ ] Registro de vendas.
- [ ] Consulta de vendas.
- [ ] Consulta de vendas por cliente.
- [ ] Atualização automática do estoque.

### Relatórios
- [ ] Valor total do estoque.
- [ ] Produtos com estoque baixo.
- [ ] Faturamento total.
- [ ] Faturamento por cliente.
- [ ] Produtos mais vendidos.
- [ ] Clientes sem compras.

## Estrutura do projeto

```text
StockFlow/
│
├── main.py
├── database.py
├── produto.py
├── cliente.py
├── venda.py
└── stockflow.db
```

## Banco de dados

O projeto utiliza SQLite para armazenar os dados em três tabelas principais:

- **clientes:** informações dos clientes.
- **produtos:** informações dos produtos e quantidades disponíveis.
- **vendas:** registros das vendas realizadas, relacionando clientes e produtos por meio de chaves estrangeiras.

## Como executar

1. Clone o repositório:

```bash
git clone https://github.com/Brunoo/StockFlow.git
```

2. Entre na pasta do projeto:

```bash
cd StockFlow
```

3. Execute o programa:

```bash
python main.py
```

O banco de dados será utilizado para armazenar as informações do sistema.

## Objetivos de aprendizado

Este projeto busca consolidar conhecimentos em:

- Programação Orientada a Objetos (POO).
- Operações CRUD.
- Manipulação de bancos de dados relacionais.
- Consultas SQL e relacionamentos entre tabelas.
- Validação e tratamento de dados.
- Organização e estruturação de projetos Python.

## Status do projeto

**Em desenvolvimento.**

Novas funcionalidades estão sendo implementadas gradualmente, com foco na organização do código e na integração entre Python e SQLite.
