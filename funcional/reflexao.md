# Etapa 06 — Reflexão sobre a implementação funcional

**Tag da etapa:** `P4-ETAPA-06` (o enunciado identifica a etapa como `[P4-ETAPA-06]`).

## Mudança de perspectiva

Nas versões imperativa e orientada a objetos, o backtracking alterava o estado do mesmo tabuleiro: colocava um número, prosseguia recursivamente e, caso a tentativa falhasse, escrevia `0` para desfazer a alteração. Na versão funcional, a pergunta central deixa de ser **“Que estado devo modificar?”** e passa a ser **“Que transformação deve ser aplicada aos dados?”**.

A função `com_valor(tabuleiro, linha, coluna, valor)` não altera o tabuleiro recebido: devolve **outro tabuleiro** com o número escolhido. Cada chamada recursiva de `resolver` recebe esse novo estado. Se um caminho falhar, basta testar outro candidato a partir do tabuleiro anterior, que permaneceu intacto. Não é necessário executar uma operação de desfazer.

## Funções puras

O núcleo é composto por funções determinísticas que não modificam os argumentos e não fazem entrada/saída, como `entrada_valida`, `congelar`, `sem_repeticoes`, `linha_do`, `coluna_do`, `bloco_do`, `linhas_validas`, `colunas_validas`, `blocos_validos`, `tabuleiro_valido`, `encontrar_vazio`, `tabuleiro_completo`, `pode_colocar`, `com_valor`, `primeira_solucao`, `resolver`, `executar` e `formatar_tabuleiro`. A composição `compor_predicados` também é pura, desde que receba predicados puros, como acontece aqui.

Uma função pura, para os mesmos argumentos, produz o mesmo resultado observável sem alterar o estado externo. Isso favorece a **transparência referencial**, isto é, a possibilidade de raciocinar sobre uma chamada por seu resultado.

## Funções impuras e interação com o mundo externo

`main()` é a borda impura: usa `print()` para apresentar o resultado no terminal. Essa operação produz um efeito colateral de saída. O núcleo `executar()` não imprime nem lê arquivos ou teclado. O tabuleiro de demonstração é construído em `main()` e entregue ao núcleo como argumento.

## Dados imutáveis e transformações

A entrada é uma lista de listas para manter o contrato das etapas anteriores. Depois da validação, `congelar()` cria uma **tupla de tuplas** (`Tabuleiro`). Tuplas não permitem alterar uma posição por atribuição. `com_valor()` cria uma nova linha e um novo tabuleiro, reaproveitando as partes imutáveis que não mudaram.

As transformações principais são: `congelar` (lista → tuplas), `com_valor` (tabuleiro → novo tabuleiro), `resolver` (tabuleiro incompleto → solução ou `None`) e `formatar_tabuleiro` (tabuleiro → texto).

## Funções de primeira classe e funções de alta ordem

Em Python, funções podem ser passadas como valores. `compor_predicados(*predicados)` recebe funções e devolve outra função que as combina com `all`. A expressão `tabuleiro_valido = compor_predicados(linhas_validas, colunas_validas, blocos_validos)` combina três verificações independentes.

`primeira_solucao(candidatos, tentar)` recebe uma função `tentar` como argumento. `resolver()` passa uma `lambda` que transforma cada candidato em um novo tabuleiro e tenta resolvê-lo. Também são usados `map`, `filter` e `all`, operações que trabalham com funções e/ou predicados.

## Composição funcional

A validação é composta de verificações menores de linhas, colunas e blocos. A resolução combina `encontrar_vazio`, `pode_colocar`, `com_valor` e `primeira_solucao` em vez de concentrar todas as operações em uma sequência de mutações. `executar` compõe validação estrutural, validação das regras, detecção de conclusão e resolução.

## Recursão

`resolver` chama a si própria para resolver o restante do tabuleiro. `primeira_solucao` também é recursiva: tenta o primeiro candidato e, se falhar, prossegue com os demais. O caso-base de `resolver` ocorre quando não há casas vazias; o de `primeira_solucao`, quando não há candidatos restantes.

## Redução de efeitos colaterais e comparação

No imperativo, `tabuleiro[linha][coluna] = numero` modifica a matriz compartilhada. Na POO, `tabuleiro.definir(...)` modifica o estado interno do objeto. No funcional, `com_valor(...)` retorna uma nova estrutura, sem modificar o argumento. A versão funcional facilita raciocinar sobre estados intermediários e testar funções isoladamente, mas cria novas tuplas e pode consumir mais memória/tempo por tentativa do que uma implementação que altera o mesmo tabuleiro. Isso é uma escolha de modelagem, não uma garantia de melhor desempenho.

## Conclusão

A maior mudança não foi abandonar o algoritmo de backtracking, e sim **representar cada tentativa como uma transformação imutável**. A solução usa funções puras, funções de primeira classe e de alta ordem, composição e recursão, mantendo a impressão do resultado fora do núcleo funcional.
