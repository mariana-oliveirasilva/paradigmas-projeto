:- module(sudoku, [sudoku/1, resolver/2, executar/3]).
:- use_module(library(clpfd)).
:- use_module(library(apply), [maplist/2, maplist/3, exclude/3]).
:- use_module(library(lists), [append/2, member/2, same_length/2]).

% Relação entre as 81 células de um Sudoku, inclusive com variáveis livres.
sudoku(Linhas) :-
    length(Linhas, 9),
    maplist(length_(9), Linhas),
    append(Linhas, Celulas),
    Celulas ins 1..9,
    unidades(Linhas, Unidades),
    maplist(all_distinct, Unidades).

length_(Tamanho, Lista) :-
    length(Lista, Tamanho).

unidades(Linhas, Unidades) :-
    transpose(Linhas, Colunas),
    blocos(Linhas, Blocos),
    append([Linhas, Colunas, Blocos], Unidades).

blocos([], []).
blocos([A, B, C | Linhas], Blocos) :-
    faixa(A, B, C, Blocos, Restantes),
    blocos(Linhas, Restantes).

faixa([], [], [], Restantes, Restantes).
faixa([A,B,C | L1], [D,E,F | L2], [G,H,I | L3],
      [[A,B,C,D,E,F,G,H,I] | Blocos], Restantes) :-
    faixa(L1, L2, L3, Blocos, Restantes).

entrada_valida(Entrada) :-
    ground(Entrada),
    is_list(Entrada),
    length(Entrada, 9),
    maplist(linha_valida, Entrada).

linha_valida(Linha) :-
    is_list(Linha),
    length(Linha, 9),
    maplist(valor_valido, Linha).

valor_valido(Valor) :-
    integer(Valor),
    between(0, 9, Valor).

% Zeros viram variáveis novas. As pistas são preservadas por unificação.
celula(0, _).
celula(Valor, Valor) :-
    between(1, 9, Valor).

linha_solucao(Entrada, Linha) :-
    maplist(celula, Entrada, Linha).

resolver(Entrada, Solucao) :-
    entrada_valida(Entrada),
    maplist(linha_solucao, Entrada, Solucao),
    sudoku(Solucao),
    append(Solucao, Celulas),
    labeling([ffc], Celulas).

% A validação inicial examina apenas as pistas de cada unidade.
sem_repeticao(Unidade) :-
    exclude(=(0), Unidade, Pistas),
    sort(Pistas, Unicas),
    same_length(Pistas, Unicas).

pistas_validas(Entrada) :-
    unidades(Entrada, Unidades),
    maplist(sem_repeticao, Unidades).

% Interface com os cinco estados definidos na Etapa 02.
executar(Entrada, Estado, Resultado) :-
    (   \+ entrada_valida(Entrada)
    ->  Estado = entrada_invalida, Resultado = nenhum
    ;   \+ pistas_validas(Entrada)
    ->  Estado = tabuleiro_invalido, Resultado = nenhum
    ;   \+ (member(Linha, Entrada), memberchk(0, Linha))
    ->  Estado = ja_resolvido, Resultado = Entrada
    ;   once(resolver(Entrada, Solucao))
    ->  Estado = solucionado, Resultado = Solucao
    ;   Estado = sem_solucao, Resultado = nenhum
    ).
