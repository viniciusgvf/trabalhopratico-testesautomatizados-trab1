Para rodar o codigo é necessario ter o pytest instalado e usar o comando "pytest".

Ou ter o uv instalado e executar "uv sync" e depois "uv run pytest".

A função a ser testada será a "deduplicate", que irá receber um pandas dataframe e uma lista (opcional) de colunas que representam a chave unica.

Nota mental:
Em algum momento tenho que informar ao professor que o golden dataset foi gerado por IA, mas que poderia pegar de uma base pre-existente da empresa... etc...
Depois, pesquisando um pouco mais sobre o que o professor falou em "Pelo menos 1 teste de propriedade (invariante), de preferência usando a biblioteca hypothesis, testando um comportamento que vale para qualquer entrada válida (não apenas um exemplo pontual).", descobri que este "hipothesis" cria pandas-datasets e ai seria possivel criar varios testes aleatorios.


>git remote add origin https://github.com/viniciusgvf/trabalhopratico-testesautomatizados-trab1