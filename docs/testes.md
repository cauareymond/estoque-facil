# Documentação de Testes — Estoque Fácil

## 1. Objetivo

Os testes foram realizados com o objetivo de verificar o funcionamento das funcionalidades do sistema, a integridade dos dados e o comportamento da aplicação diante de informações inválidas.

## 2. Ambiente de testes

- Data: 07/12/2026.
- Sistema operacional: Windows.
- Editor de código: Visual Studio Code.
- Linguagem: Python 3.14.
- Framework: Flask.
- Banco de dados: SQLite.
- Hospedagem: Render.
- Versionamento: Git e GitHub.

## 3. Testes funcionais manuais

| ID | Funcionalidade | Resultado observado | Status |
|---|---|---|---|
| T01 | Inicialização do sistema | Aplicação executada localmente | Aprovado |
| T02 | Cadastro de produtos | Produtos cadastrados com sucesso | Aprovado |
| T03 | Consulta de produtos | Produtos exibidos na tela inicial | Aprovado |
| T04 | Edição de produtos | Categoria alterada com sucesso | Aprovado |
| T05 | Exclusão de produtos | Produto removido da listagem | Aprovado |
| T06 | Pesquisa de produtos | Pesquisa pelo item arroz realizada com sucesso | Aprovado |
| T07 | Indicadores de estoque | Indicadores atualizados conforme os dados cadastrados | Aprovado |
| T08 | Persistência local | Dados mantidos após reinicialização da aplicação | Aprovado |
| T09 | Implantação online | Sistema disponibilizado na plataforma Render | Aprovado |
| T10 | Cadastro online | Produto feijão cadastrado no ambiente online | Aprovado |

## 4. Testes automatizados

Os testes automatizados foram executados utilizando a biblioteca unittest do Python.

Comando utilizado:

```bash
py -V:3.14 -m unittest discover -s tests -v
```

### Resultados

| Teste | Finalidade | Resultado |
|---|---|---|
| test_crud | Verificar operações de cadastro, consulta, edição e exclusão | OK |
| test_invalid | Verificar o tratamento de dados inválidos | OK |
| test_missing | Verificar o tratamento de registros inexistentes | OK |

Resultado apresentado no terminal:

```text
test_crud (test_app.TestEstoque.test_crud) ... ok
test_invalid (test_app.TestEstoque.test_invalid) ... ok
test_missing (test_app.TestEstoque.test_missing) ... ok

Ran 3 tests in 5.608s

OK
```

## 5. Indicadores dos testes automatizados

- Total de testes executados: 3.
- Testes aprovados: 3.
- Testes reprovados: 0.
- Taxa de aprovação: 100%.
- Tempo de execução: 5,608 segundos.

## 6. Persistência dos dados

Durante os testes locais, o servidor Flask foi interrompido e reiniciado.

Após a reinicialização, verificou-se que os produtos anteriormente cadastrados permaneceram disponíveis, demonstrando o funcionamento da persistência dos dados por meio do SQLite no ambiente local.

## 7. Testes no ambiente online

Após o envio do código-fonte ao GitHub, a aplicação foi implantada na plataforma Render.

O sistema foi acessado por meio de seu endereço público e foi realizado o cadastro de um produto para verificar o funcionamento da aplicação no ambiente online.

Endereço:
https://estoque-facil-yn9n.onrender.com

## 8. Limitações identificadas

- O plano gratuito da hospedagem pode apresentar demora após períodos de inatividade.
- A persistência permanente dos dados no ambiente online não é garantida.
- A versão atual não possui autenticação de usuários.
- Os testes de usabilidade com participantes externos ainda não estão documentados.

## 9. Evidências

As capturas de tela dos testes manuais, dos testes automatizados e da implantação estão organizadas na pasta [evidencias](evidencias), contendo 12 registros das etapas de desenvolvimento, validação e publicação do sistema.

## 10. Conclusão

Os testes realizados apresentaram resultados satisfatórios nas funcionalidades avaliadas.

Todos os testes automatizados foram aprovados, e os testes manuais demonstraram o funcionamento das principais operações de gerenciamento de estoque.

A aplicação encontra-se funcional para fins acadêmicos e demonstrativos, respeitando as limitações identificadas na versão atual.
