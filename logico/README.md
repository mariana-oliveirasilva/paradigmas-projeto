# Sudoku 9×9 — Etapa 07 (paradigma lógico)

**Identificação da etapa** — `[P4-ETAPA-07]`

**Linguagem** — Prolog (SWI-Prolog com a biblioteca CLP(FD))

## Como executar

Na raiz do repositório, abra o interpretador com os dois arquivos carregados.

```bash
swipl -s logico/sudoku.pl -s logico/exemplos.pl
```

Digite uma consulta de cada vez, incluindo o ponto final. O símbolo `?-`
já é exibido pelo interpretador. Quando houver alternativas, pressione
`;` para pedir outra resposta. Para sair, digite `halt.`.

## Modelo lógico

- **Fatos.** Cada cláusula `exemplo(Nome, Tabuleiro)` registra um tabuleiro
  associado a um nome. Consultar com `Nome` livre permite enumerar os casos.
- **Regras e relações.** `sudoku/1` afirma que existem nove linhas de nove
  células, que cada célula pertence ao domínio de 1 a 9 e que os valores
  são distintos em cada linha, coluna e bloco 3×3.
- **Variáveis e unificação.** `resolver/2` relaciona uma entrada com
  zeros a um preenchimento. Cada zero corresponde a uma variável lógica
  nova. A regra `celula(Valor, Valor)` unifica a célula da solução com
  a pista correspondente.
- **Recursão.** `blocos/2` agrupa as linhas de três em três. `faixa/5`
  relaciona cada trio de linhas aos seus três blocos.
- **Inferência e busca.** A CLP(FD) propaga as restrições para reduzir
  os domínios das variáveis. Quando ainda há escolhas, `labeling/2`
  busca valores e o Prolog usa backtracking para explorar alternativas.
  A consulta com dois preenchimentos demonstra essa propriedade.
- **Negação por falha.** `executar/3` usa `\+` para distinguir erros de
  entrada, conflitos entre pistas e ausência de zeros. `once/1` seleciona
  uma solução nessa interface. `resolver/2` permite enumerar todas.

A versão funcional gera um novo tabuleiro para cada tentativa de
preenchimento. Em Prolog, as variáveis das linhas, colunas e blocos são
compartilhadas. Uma restrição de coluna pode eliminar um valor de uma
célula e, por meio da mesma variável, afetar as possibilidades da linha
e do bloco. O código declara as relações válidas e deixa a propagação e
a busca a cargo do Prolog.

## Contrato da Etapa 02

`executar(Entrada, Estado, Resultado)` recebe uma matriz 9×9 de inteiros
de 0 a 9, com zero representando uma casa vazia.

| Estado | Resultado | Condição |
|---|---|---|
| `entrada_invalida` | `nenhum` | Formato ou valor fora do contrato |
| `tabuleiro_invalido` | `nenhum` | Repetição entre as pistas |
| `ja_resolvido` | Tabuleiro da entrada | Tabuleiro completo e válido |
| `solucionado` | Uma solução completa | Tabuleiro incompleto com solução |
| `sem_solucao` | `nenhum` | Pistas sem repetição, mas impossíveis de completar |

## Consultas comentadas

| Nº | Consulta | Resultado esperado | Explicação |
|---|---|---|---|
| 1 | `?- exemplo('CN-01', [Linha\|_]).` | `Linha = [5,3,0,0,7,0,0,0,0]` | Unifica a cabeça da lista com a primeira linha do fato. |
| 2 | `?- exemplo('CN-01', T), executar(T, Estado, [Linha\|_]).` | `Estado = solucionado, Linha = [5,3,4,6,7,8,9,1,2]` | Resolve um tabuleiro incompleto e exibe a primeira linha preenchida. |
| 3 | `?- exemplo('CL-01', T), once(resolver(T, [Linha\|_])), nth1(9, Linha, X).` | `X = 2` | Infere o valor da única casa vazia, na primeira linha. |
| 4 | `?- exemplo('CL-02', T), sudoku(T).` | `true`, com `T` ligado ao exemplo | Confirma que o tabuleiro completo satisfaz as 27 restrições de distinção. |
| 5 | `?- exemplo('CL-02', T), executar(T, Estado, T).` | `Estado = ja_resolvido` | Verifica que a interface devolve o mesmo tabuleiro completo. |
| 6 | `?- exemplo('CL-03', T), executar(T, Estado, S), sudoku(S).` | `Estado = solucionado` e `S` é um Sudoku completo válido | Gera um preenchimento a partir do tabuleiro vazio. |
| 7 | `?- exemplo('CI-01', T), executar(T, Estado, R).` | `Estado = entrada_invalida, R = nenhum` | Detecta uma matriz com apenas oito linhas. |
| 8 | `?- exemplo('CI-02', T), executar(T, Estado, R).` | `Estado = entrada_invalida, R = nenhum` | Detecta o valor 10, fora do intervalo de entrada. |
| 9 | `?- exemplo(repetido, T), executar(T, Estado, R).` | `Estado = tabuleiro_invalido, R = nenhum` | Detecta duas pistas com valor 5 na primeira linha e no primeiro bloco. |
| 10 | `?- exemplo(sem_solucao, T), executar(T, Estado, R).` | `Estado = sem_solucao, R = nenhum` | A primeira célula exige 9 pela linha, mas a coluna já contém 9. |
| 11 | `?- findall(X, (exemplo(duas_solucoes, T), resolver(T, [Linha\|_]), nth1(4, Linha, X)), Valores), msort(Valores, Ordenados).` | `Ordenados = [6,7]` | Enumera duas soluções que diferem na quarta célula da primeira linha. |
| 12 | `?- exemplo('CN-01', T), resolver(T, [[9\|_]\|_]).` | `false` | Rejeita uma solução que contradiz a pista 5 na primeira célula. |

## Testes

```bash
swipl -q -s logico/test_sudoku.pl -g run_tests -t halt
```

## Tag Git

Crie a tag `P4-ETAPA-07` no commit de entrega. O enunciado usa
`[P4-ETAPA-07]` como identificação, mas o caractere `[` é inválido
em nomes de referências do Git.
