# Estoque Fácil
Protótipo acadêmico de gestão de estoque de restaurantes. Python, Flask, SQLite, HTML, CSS e JavaScript.

## Executar no Windows
1. `py -V:3.14 -m pip install -r requirements.txt`
2. `py -V:3.14 app.py`
3. Abra http://127.0.0.1:5000

## Manual
Clique em Novo produto, informe nome, categoria, quantidade, unidade e mínimo, e salve. Use Editar para atualizar o estoque e Excluir para remover um registro. A pesquisa filtra nome e categoria. O alerta aparece quando a quantidade é menor ou igual ao mínimo.

## Testes
`py -V:3.14 -m unittest discover -s tests -v`

## Limitações
Demonstração sem autenticação, sem controle de acesso e sem proteção CSRF. Não usar dados reais nem expor como sistema de produção. Para hospedagem de demonstração, usar armazenamento persistente e acesso restrito quando possível. O servidor Flask local é apenas para desenvolvimento.
