# Documentação do Banco de Dados — Estoque Fácil

## 1. Introdução

O sistema Estoque Fácil utiliza o SQLite como sistema de gerenciamento de banco de dados, permitindo o armazenamento e a recuperação das informações dos produtos cadastrados.

## 2. Características técnicas

- Banco de dados: SQLite.
- Linguagem de integração: Python.
- Biblioteca: sqlite3.
- Arquivo local: instance/estoque.db.
- Tabela: produtos.
- Chave primária: id.

## 3. Dicionário de dados

| Campo | Tipo | Restrição | Descrição |
|---|---|---|---|
| id | INTEGER | PRIMARY KEY | Identificador único do produto |
| nome | TEXT | NOT NULL | Nome do produto |
| categoria | TEXT | NOT NULL | Categoria do produto |
| quantidade | REAL | NOT NULL, CHECK >= 0 | Quantidade disponível |
| unidade | TEXT | NOT NULL | Unidade de medida |
| estoque_minimo | REAL | NOT NULL, CHECK >= 0 | Limite mínimo de estoque |
| criado_em | TEXT | DEFAULT CURRENT_TIMESTAMP | Data e hora do cadastro |

## 4. Modelo entidade-relacionamento

```mermaid
erDiagram
    PRODUTOS {
        INTEGER id PK
        TEXT nome
        TEXT categoria
        REAL quantidade
        TEXT unidade
        REAL estoque_minimo
        TEXT criado_em
    }
```

## 5. Regras de negócio

- Cada produto possui um identificador único.
- O nome deve possuir até 100 caracteres.
- A categoria deve possuir até 80 caracteres.
- As quantidades devem ser finitas e estar entre zero e um bilhão.
- As unidades permitidas são kg, L, un, g e ml.
- O estoque é considerado baixo quando a quantidade disponível é menor ou igual ao estoque mínimo.
- A data e a hora do cadastro são registradas automaticamente por padrão.

## 6. Operações realizadas

O sistema implementa as quatro operações fundamentais de manipulação de dados (CRUD):

- CREATE: cadastro de produtos.
- READ: consulta e pesquisa de produtos.
- UPDATE: edição de produtos.
- DELETE: exclusão de produtos.

## 7. Integridade e segurança

O sistema utiliza consultas SQL parametrizadas, validação dos dados recebidos e restrições de integridade no banco de dados.

## 8. Persistência dos dados

Durante os testes locais, foi realizado o encerramento e a reinicialização da aplicação. Os produtos cadastrados permaneceram armazenados, confirmando a persistência dos dados no ambiente local.

No ambiente de hospedagem gratuito do Render, o armazenamento local não é permanente, podendo ocorrer perda dos registros após reinicializações ou novas implantações.

## 9. Conclusão

A estrutura do banco de dados atende às funcionalidades propostas para o Estoque Fácil, permitindo o gerenciamento simplificado dos insumos e o acompanhamento das quantidades disponíveis em estoque.