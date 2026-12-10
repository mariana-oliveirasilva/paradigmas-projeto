# ETAPA 08 — Comparação entre funcional e lógico

**Projeto:** Sistema de resolução e validação de Sudoku 9×9

**Tag de entrega:** `P4-ETAPA-08`

## Introdução

Esta etapa compara a implementação funcional em Python (Etapa 06) com a implementação lógica em Prolog (Etapa 07). Ambas resolvem o mesmo Sudoku clássico, preservam os números originais e seguem o contrato semântico da Etapa 02. A diferença fundamental está na forma de formular o problema: no paradigma funcional, construímos uma solução por meio de funções e transformações de dados. No paradigma lógico, descrevemos as relações e restrições que um tabuleiro precisa satisfazer.

A análise considera o código efetivamente produzido no projeto.

## 1. Representação

Na implementação funcional, o tabuleiro entra como uma lista de listas. Depois da validação, a função `congelar` o converte em uma tupla de tuplas, em que cada posição contém um inteiro e o número zero representa uma casa vazia.

```python
def congelar(valores):
    return tuple(map(tuple, valores))
```

Quando um número é escolhido, a função `com_valor` cria uma nova linha e um novo tabuleiro, reaproveitando as partes imutáveis que não mudaram. Assim, cada tentativa possui seu próprio estado e o tabuleiro anterior continua disponível.

Na implementação lógica, a entrada também contém zeros, mas a regra `maplist(linha_solucao, Entrada, Solucao)` relaciona as pistas a uma matriz de solução. A cláusula `celula(0, _).` permite que cada posição vazia corresponda a uma variável lógica livre. A cláusula `celula(Valor, Valor)` preserva as pistas de 1 a 9 por unificação.

As variáveis recebem domínios finitos e são compartilhadas entre as restrições de linhas, colunas e blocos. O mesmo elemento lógico participa das três relações. A representação funcional descreve estados sucessivos do tabuleiro. A representação lógica descreve as condições que determinam quais preenchimentos são possíveis.

## 2. Controle

Na versão funcional, o programador define a sequência de transformações. A função `resolver` localiza a primeira casa vazia com `encontrar_vazio`, usa `pode_colocar` para filtrar os candidatos e passa uma função anônima a `primeira_solucao`:

```python
return primeira_solucao(
    candidatos,
    lambda valor: resolver(com_valor(tabuleiro, linha, coluna, valor)),
)
```

A estratégia de escolha da posição, a ordem dos números e o tratamento de tentativas malsucedidas estão explícitos no código Python.

Em Prolog, o predicado `sudoku/1` declara as condições do problema. O trecho abaixo estabelece o domínio das células e a restrição de distinção dos valores em cada uma das 27 unidades do Sudoku:

```prolog
append(Linhas, Celulas),
Celulas ins 1..9,
unidades(Linhas, Unidades),
maplist(all_distinct, Unidades).
```

O predicado `resolver/2` usa essas condições para relacionar o tabuleiro inicial à solução. A biblioteca CLP(FD), de programação lógica por restrições sobre domínios finitos, propaga as restrições. A chamada `labeling([ffc], Celulas)` solicita a busca por valores que satisfaçam todas elas.

O programador ainda escolhe a estratégia de busca com a opção `ffc` e define a ordem das metas. O mecanismo de Prolog realiza a propagação, a escolha de alternativas e o backtracking. Na interface `executar/3`, o programador também define a ordem das verificações que classificam os resultados.

## 3. Busca

As duas implementações utilizam backtracking, com diferenças importantes na maneira de explorar as alternativas.

Na versão funcional:

1. `encontrar_vazio` seleciona a primeira posição vazia na ordem das linhas.
2. `pode_colocar` verifica os valores de 1 a 9 nas três unidades da posição.
3. `com_valor` constrói um novo tabuleiro para cada candidato tentado.
4. `resolver` tenta completar o novo estado.
5. Se a tentativa falhar, `primeira_solucao` passa ao próximo candidato usando o estado anterior.

Na versão lógica, as restrições podem reduzir simultaneamente os domínios de diversas células antes de uma escolha concreta. Por exemplo, se uma célula já tem restrições que eliminam os valores de 1 a 8, seu domínio restante contém apenas 9. Essa informação pode se propagar para outras células relacionadas.

Quando ainda restam alternativas, `labeling([ffc], Celulas)` prioriza variáveis com domínios menores e, em caso de empate, favorece as que participam de mais restrições, conforme a estratégia da biblioteca. O backtracking de Prolog permite retornar a pontos de escolha quando uma alternativa se torna incompatível.

A versão funcional facilita acompanhar manualmente a árvore de tentativas. A lógica pode reduzir o espaço de busca antecipadamente graças à propagação. Isso pode favorecer a resolução de tabuleiros difíceis, embora ambas as estratégias ainda possam exigir busca combinatória. Uma conclusão de desempenho exigiria medições com os mesmos casos, pois a biblioteca de restrições também possui custos próprios.

## 4. Recursão

Na versão funcional, a recursão é central para a implementação da busca. `resolver` chama novamente a si mesma após criar um tabuleiro com uma casa preenchida. Seu caso-base ocorre quando não existe posição vazia. Já `primeira_solucao` chama a si mesma com os candidatos restantes quando uma tentativa devolve `None`. Se a lista de candidatos estiver vazia, a função retorna `None`.

Na versão lógica, a recursão aparece explicitamente na decomposição estrutural do tabuleiro. `blocos/2` processa grupos de três linhas, enquanto `faixa/5` extrai grupos de três elementos de cada linha para formar blocos 3×3.

O caso-base de `blocos/2` é:

```prolog
blocos([], []).
```

Seu caso recursivo é:

```prolog
blocos([A, B, C | Linhas], Blocos) :-
    faixa(A, B, C, Blocos, Restantes),
    blocos(Linhas, Restantes).
```

A recursão funcional explora estados possíveis. A recursão lógica escrita no projeto organiza as relações entre as listas, e a busca pelos preenchimentos é conduzida pela biblioteca e pelo mecanismo de resolução do Prolog.

## 5. Determinismo

As funções puras da implementação funcional, como `congelar`, `com_valor`, `pode_colocar` e `executar`, produzem o mesmo resultado para os mesmos argumentos. A resolução possui alternativas internas, mas `primeira_solucao` retorna somente a primeira solução encontrada ou `None`.

Na implementação lógica, os predicados que verificam uma entrada concreta, como `entrada_valida/1` e `pistas_validas/1`, podem ter sucesso ou falhar sem apresentar soluções alternativas distintas. A interface `executar/3` utiliza `once(resolver(Entrada, Solucao))` para devolver apenas um resultado de resolução para uma entrada válida incompleta.

O predicado `resolver/2`, por sua vez, pode produzir várias respostas por backtracking. O fato `duas_solucoes` da Etapa 07 fornece um exemplo concreto. Quatro casas foram removidas do tabuleiro completo:

| Posição (linha, coluna) | Solução A | Solução B |
|---|---:|---:|
| (1, 4) | 6 | 7 |
| (1, 5) | 7 | 6 |
| (4, 4) | 7 | 6 |
| (4, 5) | 6 | 7 |

As posições da tabela começam em 1. A versão funcional retorna a solução A para essa entrada. Em Prolog, é possível consultar todos os valores da quarta célula da primeira linha:

```prolog
?- findall(X,
           (exemplo(duas_solucoes, T),
            resolver(T, [Linha|_]),
            nth1(4, Linha, X)),
           Valores),
   msort(Valores, Ordenados).
```

Resultado: `Ordenados = [6,7]`.

O Sudoku admite duas soluções nesse exemplo. O comportamento de cada interface depende de como ela expõe essas alternativas. A versão funcional também poderia enumerá-las mediante uma adaptação de `primeira_solucao` e `resolver`.

## 6. Legibilidade

A versão funcional apresenta funções com responsabilidades pequenas e nomes que descrevem as operações. As chamadas `encontrar_vazio`, `pode_colocar` e `com_valor` deixam claro o caminho percorrido durante a resolução. Para compreender o algoritmo de backtracking e investigar um erro em uma tentativa específica, essa organização é bastante legível.

A versão lógica concentra as regras do domínio em `sudoku/1`. O domínio de 1 a 9 e a chamada a `all_distinct` exprimem diretamente as propriedades matemáticas que caracterizam um Sudoku válido. Isso torna a formulação das regras mais compacta.

Por outro lado, compreender variáveis lógicas, unificação, domínios, propagação e a diferença entre sucesso, falha e múltiplas respostas exige familiaridade com Prolog. A versão funcional facilita acompanhar o fluxo da busca; a lógica facilita reconhecer as restrições do problema.

## 7. Manutenção

Na versão funcional, operações como extrair linhas, colunas e blocos, verificar valores e construir novos estados podem ser testadas isoladamente. A pureza dessas funções reduz a dependência de estado externo. Uma alteração na estratégia de busca, como escolher a casa vazia com menos candidatos disponíveis, pode ser concentrada na seleção da posição em `resolver` e na função que a auxilia.

Na versão lógica, mudanças nas regras do Sudoku podem ser descritas como novas restrições. Por exemplo, no Sudoku diagonal, as duas diagonais principais também devem conter valores distintos. Seria possível acrescentar essas duas unidades a `unidades/2`, reutilizada tanto por `sudoku/1` quanto por `pistas_validas/1`. Dessa forma, a validação inicial e a busca passariam a considerar as novas regras.

Na funcional, essa mesma modificação exigiria incluir as diagonais na validação composta por `compor_predicados` e adaptar `pode_colocar` para verificar candidatos nas diagonais quando aplicável.

A versão funcional favorece modificações que envolvem controle explícito e transformações. A lógica favorece a extensão de restrições e consultas. Mudanças de tamanho, como um Sudoku 16×16, exigiriam adaptações nas duas implementações, pois as dimensões e os blocos 3×3 estão definidos no código atual.

## 8. Expressividade

A programação funcional foi mais expressiva na transformação de dados imutáveis. A função `com_valor` traduz a ideia de gerar um novo estado sem alterar o original. A expressão

```python
tabuleiro_valido = compor_predicados(
    linhas_validas, colunas_validas, blocos_validos
)
```

combina funções de validação por meio de uma função de alta ordem. O estilo funcional também deixa explícito como resolver, formatar e retornar dados.

A programação lógica foi mais expressiva ao representar as exigências matemáticas do Sudoku. A expressão `Celulas ins 1..9` declara o domínio de todas as células e `maplist(all_distinct, Unidades)` declara que os valores de cada unidade são distintos. A unificação preserva as pistas e relaciona os argumentos da consulta. O código pode ser usado para resolver o Sudoku, verificar um preenchimento compatível ou enumerar as soluções de uma entrada concreta.

As consultas tornam natural formular perguntas sobre as soluções, como quais valores uma casa pode assumir entre os preenchimentos válidos. Na implementação funcional atual, responder a essa pergunta para todas as soluções exigiria modificar a busca para retornar uma coleção ou um iterador de soluções.

## 9. Conclusão

A implementação funcional foi adequada para expressar o Sudoku como uma sequência de transformações puras, com tabuleiros imutáveis e uma estratégia de backtracking explícita. Esse modelo facilita testes unitários, análise do fluxo de execução e mudanças específicas no algoritmo. Em contrapartida, o programador precisa definir a escolha de candidatos, administrar as tentativas recursivas e construir novas estruturas durante a busca.

A implementação lógica foi adequada para expressar o Sudoku como um problema de satisfação de restrições. A propagação de domínios e o backtracking do Prolog reduzem a quantidade de lógica de busca escrita manualmente. A possibilidade de enumerar respostas também favorece consultas sobre soluções alternativas e a extensão de regras. Por outro lado, a depuração do processo de inferência pode ser menos familiar e o desempenho depende das restrições adotadas e da estratégia de rotulagem.

Os dois paradigmas preservam as regras fundamentais e o contrato de resultados do projeto. Para estudar e modificar diretamente o algoritmo de busca, a versão funcional oferece maior visibilidade sobre as etapas. Para declarar restrições e consultar preenchimentos compatíveis, a versão lógica oferece maior expressividade. A escolha depende, portanto, das características do problema e do tipo de evolução desejado.

## Arquivos de referência

- [Implementação funcional](../funcional/sudoku.py) e [reflexão da Etapa 06](../funcional/reflexao.md).
- [Implementação lógica](../logico/sudoku.pl), [exemplos](../logico/exemplos.pl) e [consultas da Etapa 07](../logico/README.md).
- [Contrato semântico e casos da Etapa 02](../testes/casos.md).
