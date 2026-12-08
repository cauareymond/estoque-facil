# Diagramas UML — Estoque Fácil

## 1. Introdução

Os diagramas apresentados neste documento representam a estrutura, as funcionalidades e o comportamento do sistema Estoque Fácil, desenvolvido para auxiliar pequenos restaurantes no gerenciamento de seus estoques.

## 2. Diagrama de casos de uso

O diagrama representa as principais funcionalidades disponíveis para o usuário.

```mermaid
flowchart LR
    U["👤 Usuário"]
    subgraph S["Sistema Estoque Fácil"]
        A([Cadastrar produto])
        B([Consultar estoque])
        C([Pesquisar produto])
        D([Editar produto])
        E([Excluir produto])
        F([Visualizar situação do estoque])
    end
    U --- A
    U --- B
    U --- C
    U --- D
    U --- E
    U --- F
```

## 3. Diagrama de classes

Representação conceitual da entidade Produto, baseada na estrutura real da tabela produtos do banco de dados SQLite.

```mermaid
classDiagram
    class Produto {
        +Integer id
        +Text nome
        +Text categoria
        +Real quantidade
        +Text unidade
        +Real estoque_minimo
        +Text criado_em
    }
```

A entidade Produto representa os dados armazenados no sistema. A implementação utiliza SQLite diretamente, sem uma classe Python específica para essa entidade.

## 4. Diagrama de sequência

O diagrama apresenta a comunicação entre o usuário, a interface, o controlador, o módulo de conexão e o banco de dados durante o cadastro de um produto.

```mermaid
sequenceDiagram
    actor U as Usuário
    participant V as Interface
    participant C as Controller
    participant M as Model
    participant B as SQLite

    U->>V: Selecionar novo produto
    V->>C: GET /novo
    C-->>V: Exibir formulário
    U->>V: Preencher informações
    V->>C: POST /novo
    C->>C: Validar informações

    alt Dados válidos
        C->>M: Solicitar conexão
        M->>B: Abrir conexão
        C->>B: Executar INSERT
        B-->>C: Resultado da operação
        C-->>V: Redirecionar para listagem
        V->>C: GET /
        C->>B: Consultar produtos
        B-->>C: Retornar registros
        C-->>V: Renderizar painel
        V-->>U: Exibir produto cadastrado
    else Dados inválidos
        C-->>V: Retornar formulário e HTTP 400
        V-->>U: Exibir mensagem de erro
    end
```

## 5. Diagrama de atividades

O diagrama representa o fluxo de cadastro, validação e classificação da situação do estoque.

```mermaid
flowchart TD
    A((Início)) --> B[Acessar Estoque Fácil]
    B --> C[Selecionar novo produto]
    C --> D[Preencher formulário]
    D --> E{Dados válidos?}
    E -->|Não| F[Exibir mensagem de erro]
    F --> D
    E -->|Sim| G[Salvar produto no SQLite]
    G --> H{Quantidade menor ou igual ao mínimo?}
    H -->|Sim| I[Classificar como estoque baixo]
    H -->|Não| J[Classificar como estoque normal]
    I --> K[Atualizar painel]
    J --> K
    K --> L((Fim))
```

## 6. Arquitetura do sistema

O sistema apresenta uma organização baseada no padrão MVC, separando a interface, o controle das operações e o acesso ao banco de dados.

```mermaid
flowchart TD
    U[Usuário]
    V["View - HTML, CSS e JavaScript"]
    C["Controller - controllers.py"]
    M["Model - models.py"]
    B[(Banco de dados SQLite)]

    U <--> V
    V <--> C
    C --> M
    M -->|Fornece conexão| C
    C <-->|Operações SQL| B
```

## 7. Conclusão

A modelagem permite compreender as funcionalidades, a organização e os fluxos de execução do Estoque Fácil, auxiliando na documentação, manutenção e evolução do sistema.