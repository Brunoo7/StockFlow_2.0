# StockFlow

Sistema de gerenciamento de estoque, clientes e vendas desenvolvido em Python e SQLite.

## Sobre o projeto

O StockFlow é um projeto de portfólio desenvolvido com o objetivo de aplicar conhecimentos de programação orientada a objetos, manipulação de bancos de dados relacionais e operações CRUD.

O sistema permite gerenciar produtos, clientes e vendas, além de gerar relatórios sobre o estoque e o desempenho comercial.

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

- [x] Cadastro de clientes.
- [x] Listagem de clientes.
- [x] Busca por ID.

### Vendas

- [x] Registro de vendas.
- [x] Listagem de vendas.
- [x] Consulta de vendas por cliente.
- [x] Verificação da existência de clientes e produtos.
- [x] Verificação de estoque disponível.
- [x] Atualização automática do estoque após uma venda.
- [x] Registro automático de data e hora da venda.

### Relatórios

- [x] Valor total do estoque.
- [x] Produtos com estoque baixo.
- [x] Faturamento total.
- [x] Faturamento por cliente.
- [x] Produtos mais vendidos.
- [x] Clientes sem compras.

### Interface

- [x] Menu principal.
- [x] Submenus para gerenciamento de produtos e clientes.
- [x] Menu de consulta de vendas.
- [x] Menu de relatórios.

## Estrutura do projeto

```text
StockFlow_2.0/
│
├──.gitignore
├── main.py
├── database.py
├── produtos.py
├── clientes.py
├── vendas.py
└── stockflow.db
```

## Banco de dados

O projeto utiliza SQLite para armazenar os dados em três tabelas principais:

- **clientes:** informações dos clientes.
- **produtos:** informações dos produtos, categorias, preços e quantidades disponíveis.
- **vendas:** registros das vendas realizadas, relacionando clientes e produtos por meio de chaves estrangeiras.

## Como executar

1. Clone o repositório:

```bash
git clone https://github.com/Brunoo7/StockFlow_2.0.git
```

2. Entre na pasta do projeto:

```bash
cd StockFlow_2.0
```

3. Execute o programa:

```bash
python main.py
```

O banco de dados SQLite será utilizado para armazenar as informações do sistema.

## Objetivos de aprendizado

Este projeto busca consolidar conhecimentos em:

- Programação Orientada a Objetos (POO).
- Operações CRUD.
- Manipulação de bancos de dados relacionais.
- Consultas SQL e relacionamentos entre tabelas.
- JOIN, GROUP BY e funções de agregação.
- Validação e tratamento de dados.
- Organização e estruturação de projetos Python.
- Integração entre Python e SQLite.

## Status do projeto

**Concluído.**

O StockFlow foi desenvolvido como projeto de aprendizado e portfólio, reunindo funcionalidades de gerenciamento de produtos, clientes, vendas e relatórios utilizando Python e SQLite.
