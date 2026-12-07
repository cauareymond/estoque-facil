# Planejamento reconstruído — PIT II
A documentação anterior da PIT I não está disponível. Este planejamento descreve a proposta atual, sem alegar entrega anterior.

Objetivo: facilitar o controle de insumos de pequenos restaurantes.

RF: cadastrar, listar, editar, excluir, pesquisar, atualizar quantidade, alertar estoque baixo e exibir resumo. RNF: interface responsiva, validação de entradas, persistência e acesso pelo navegador.

Arquitetura inspirada em MVC: models.py (persistência), controllers.py (rotas e validação), templates e static (interface), app.py (inicialização).

## Modelo de dados
Produto: id INTEGER chave primária; nome TEXT obrigatório até 100 caracteres; categoria TEXT obrigatória até 80; quantidade REAL não negativa; unidade TEXT (kg, L, un, g, ml); estoque_minimo REAL não negativo; criado_em TEXT com data/hora automática. Uma entidade, sem relacionamentos externos no escopo inicial.

## Caso de uso
Ator: operador. Cadastra, consulta, pesquisa, edita e exclui produtos. O sistema valida os dados, persiste alterações e calcula alertas.

## Sequência de cadastro
Operador → formulário → controlador Flask → validação → modelo SQLite → confirmação por redirecionamento à listagem.

## Testes de usuários
Registrar nome, data, perfil real, funções testadas com sucesso, falhas, funções não testadas e evidências. Não preencher resultados antes da execução.
