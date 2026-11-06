"""Etapa 06 — Sudoku 9x9 em estilo predominantemente funcional.

O núcleo usa tuplas imutáveis e funções puras. A saída fica em main().
"""

from typing import Callable, Optional, TypeAlias

Tabuleiro: TypeAlias = tuple[tuple[int, ...], ...]
Posicao: TypeAlias = tuple[int, int]
Predicado: TypeAlias = Callable[[Tabuleiro], bool]

ENTRADA_INVALIDA = "ENTRADA_INVALIDA"
TABULEIRO_INVALIDO = "TABULEIRO_INVALIDO"
JA_RESOLVIDO = "JA_RESOLVIDO"
SOLUCIONADO = "SOLUCIONADO"
SEM_SOLUCAO = "SEM_SOLUCAO"


def entrada_valida(valores: object) -> bool:
    """Verifica o contrato de entrada: lista 9x9 de inteiros de 0 a 9."""
    return (
        isinstance(valores, list)
        and len(valores) == 9
        and all(
            isinstance(linha, list)
            and len(linha) == 9
            and all(type(valor) is int and 0 <= valor <= 9 for valor in linha)
            for linha in valores
        )
    )


def congelar(valores: list[list[int]]) -> Tabuleiro:
    """Transforma a entrada validada em tuplas imutáveis, sem alterá-la."""
    return tuple(map(tuple, valores))


def sem_repeticoes(valores: tuple[int, ...]) -> bool:
    """Ignora zeros e verifica se os números preenchidos são únicos."""
    preenchidos = tuple(filter(lambda numero: numero != 0, valores))
    return len(preenchidos) == len(set(preenchidos))


def linha_do(tabuleiro: Tabuleiro, indice: int) -> tuple[int, ...]:
    return tabuleiro[indice]


def coluna_do(tabuleiro: Tabuleiro, indice: int) -> tuple[int, ...]:
    return tuple(linha[indice] for linha in tabuleiro)


def bloco_do(tabuleiro: Tabuleiro, linha: int, coluna: int) -> tuple[int, ...]:
    inicio_linha, inicio_coluna = (linha // 3) * 3, (coluna // 3) * 3
    return tuple(
        tabuleiro[i][j]
        for i in range(inicio_linha, inicio_linha + 3)
        for j in range(inicio_coluna, inicio_coluna + 3)
    )


def compor_predicados(*predicados: Predicado) -> Predicado:
    """Função de alta ordem: combina funções recebidas como argumentos."""
    return lambda tabuleiro: all(predicado(tabuleiro) for predicado in predicados)


def linhas_validas(tabuleiro: Tabuleiro) -> bool:
    return all(sem_repeticoes(linha_do(tabuleiro, i)) for i in range(9))


def colunas_validas(tabuleiro: Tabuleiro) -> bool:
    return all(sem_repeticoes(coluna_do(tabuleiro, i)) for i in range(9))


def blocos_validos(tabuleiro: Tabuleiro) -> bool:
    return all(
        sem_repeticoes(bloco_do(tabuleiro, linha, coluna))
        for linha in range(0, 9, 3)
        for coluna in range(0, 9, 3)
    )


# Funções de primeira classe são passadas a outra função para compor a validação.
tabuleiro_valido = compor_predicados(linhas_validas, colunas_validas, blocos_validos)


def encontrar_vazio(tabuleiro: Tabuleiro) -> Optional[Posicao]:
    return next(
        ((linha, coluna) for linha in range(9) for coluna in range(9)
         if tabuleiro[linha][coluna] == 0),
        None,
    )


def tabuleiro_completo(tabuleiro: Tabuleiro) -> bool:
    return encontrar_vazio(tabuleiro) is None


def pode_colocar(tabuleiro: Tabuleiro, linha: int, coluna: int, valor: int) -> bool:
    return (
        valor not in linha_do(tabuleiro, linha)
        and valor not in coluna_do(tabuleiro, coluna)
        and valor not in bloco_do(tabuleiro, linha, coluna)
    )


def com_valor(tabuleiro: Tabuleiro, linha: int, coluna: int, valor: int) -> Tabuleiro:
    """Retorna um NOVO tabuleiro; nunca modifica o tabuleiro recebido."""
    nova_linha = tabuleiro[linha][:coluna] + (valor,) + tabuleiro[linha][coluna + 1:]
    return tabuleiro[:linha] + (nova_linha,) + tabuleiro[linha + 1:]


def primeira_solucao(candidatos: tuple[int, ...], tentar: Callable[[int], Optional[Tabuleiro]]) -> Optional[Tabuleiro]:
    """Alta ordem e recursão: avalia candidatos até encontrar uma solução."""
    if not candidatos:
        return None
    resultado = tentar(candidatos[0])
    return resultado if resultado is not None else primeira_solucao(candidatos[1:], tentar)


def resolver(tabuleiro: Tabuleiro) -> Optional[Tabuleiro]:
    """Backtracking funcional: ramificações usam novos tabuleiros imutáveis."""
    vazio = encontrar_vazio(tabuleiro)
    if vazio is None:
        return tabuleiro

    linha, coluna = vazio
    candidatos = tuple(filter(
        lambda valor: pode_colocar(tabuleiro, linha, coluna, valor),
        range(1, 10),
    ))
    return primeira_solucao(
        candidatos,
        lambda valor: resolver(com_valor(tabuleiro, linha, coluna, valor)),
    )


def executar(valores: object) -> tuple[str, Optional[Tabuleiro]]:
    """Núcleo puro: mesma entrada => mesmo resultado, sem alterar a entrada."""
    if not entrada_valida(valores):
        return ENTRADA_INVALIDA, None
    tabuleiro = congelar(valores)
    if not tabuleiro_valido(tabuleiro):
        return TABULEIRO_INVALIDO, None
    if tabuleiro_completo(tabuleiro):
        return JA_RESOLVIDO, tabuleiro
    solucao = resolver(tabuleiro)
    return (SOLUCIONADO, solucao) if solucao is not None else (SEM_SOLUCAO, None)


def formatar_tabuleiro(tabuleiro: Tabuleiro) -> str:
    return "\n".join(" ".join(map(str, linha)) for linha in tabuleiro)


def main() -> None:
    """Borda impura: exibe o resultado no terminal (efeito colateral de saída)."""
    valores = [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9],
    ]
    status, tabuleiro = executar(valores)
    print(status)
    if tabuleiro is not None:
        print(formatar_tabuleiro(tabuleiro))


if __name__ == "__main__":
    main()
