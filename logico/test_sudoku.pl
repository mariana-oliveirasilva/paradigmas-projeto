:- begin_tests(sudoku).
:- use_module(sudoku).
:- use_module(exemplos).
:- use_module(library(lists), [member/2, nth1/3]).

test(casos_normais, [forall((between(1, 10, N),
                            format(atom(Nome), 'CN-~|~`0t~d~2+', [N])))]) :-
    exemplo(Nome, Entrada),
    executar(Entrada, solucionado, Resultado),
    ground(Resultado),
    once(resolver(Entrada, Resultado)).

test(ultima_celula_da_linha) :-
    exemplo('CL-01', Entrada),
    executar(Entrada, solucionado, Resultado),
    exemplo('CL-02', Resultado).

test(ja_resolvido) :-
    exemplo('CL-02', Entrada),
    executar(Entrada, ja_resolvido, Resultado),
    Resultado == Entrada.

test(vazio) :-
    exemplo('CL-03', Entrada),
    executar(Entrada, solucionado, Resultado),
    ground(Resultado),
    once(sudoku(Resultado)).

test(entrada_invalida, [forall(member(Nome, ['CI-01', 'CI-02']))]) :-
    exemplo(Nome, Entrada),
    executar(Entrada, entrada_invalida, nenhum).

test(pistas_repetidas) :-
    exemplo(repetido, Entrada),
    executar(Entrada, tabuleiro_invalido, nenhum).

test(sem_solucao) :-
    exemplo(sem_solucao, Entrada),
    executar(Entrada, sem_solucao, nenhum).

test(enumera_duas_solucoes, true(Ordenados == [6, 7])) :-
    exemplo(duas_solucoes, Entrada),
    findall(X, (resolver(Entrada, [Linha | _]), nth1(4, Linha, X)), Valores),
    msort(Valores, Ordenados).

test(pista_preservada, [fail]) :-
    exemplo('CN-01', Entrada),
    resolver(Entrada, [[9 | _] | _]).

:- end_tests(sudoku).
