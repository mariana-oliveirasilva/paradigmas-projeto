"""Testes automatizados da implementação funcional (biblioteca padrão)."""
import unittest
from sudoku import (
    executar, congelar, com_valor, tabuleiro_valido, SOLUCIONADO,
    JA_RESOLVIDO, TABULEIRO_INVALIDO, ENTRADA_INVALIDA, SEM_SOLUCAO,
)

SOLUCAO = [
    [5,3,4,6,7,8,9,1,2], [6,7,2,1,9,5,3,4,8], [1,9,8,3,4,2,5,6,7],
    [8,5,9,7,6,1,4,2,3], [4,2,6,8,5,3,7,9,1], [7,1,3,9,2,4,8,5,6],
    [9,6,1,5,3,7,2,8,4], [2,8,7,4,1,9,6,3,5], [3,4,5,2,8,6,1,7,9],
]

class TestSudokuFuncional(unittest.TestCase):
    def test_ja_resolvido(self):
        self.assertEqual(executar(SOLUCAO)[0], JA_RESOLVIDO)

    def test_uma_casa_vazia(self):
        entrada = [linha[:] for linha in SOLUCAO]
        entrada[0][2] = 0
        self.assertEqual(executar(entrada), (SOLUCIONADO, congelar(SOLUCAO)))

    def test_resolucao_e_entrada_preservada(self):
        entrada = [linha[:] for linha in SOLUCAO]
        entrada[0][2] = 0
        original = [linha[:] for linha in entrada]
        self.assertEqual(executar(entrada)[0], SOLUCIONADO)
        self.assertEqual(entrada, original)

    def test_entrada_invalida_dimensoes(self):
        self.assertEqual(executar([[0]*9]*8)[0], ENTRADA_INVALIDA)

    def test_entrada_invalida_valor(self):
        entrada = [linha[:] for linha in SOLUCAO]
        entrada[0][0] = 10
        self.assertEqual(executar(entrada)[0], ENTRADA_INVALIDA)

    def test_entrada_invalida_bool(self):
        entrada = [linha[:] for linha in SOLUCAO]
        entrada[0][0] = True
        self.assertEqual(executar(entrada)[0], ENTRADA_INVALIDA)

    def test_tabuleiro_invalido(self):
        entrada = [linha[:] for linha in SOLUCAO]
        entrada[0][0] = 3
        self.assertEqual(executar(entrada)[0], TABULEIRO_INVALIDO)

    def test_immutabilidade(self):
        original = congelar(SOLUCAO)
        alterado = com_valor(original, 0, 0, 0)
        self.assertEqual(original[0][0], 5)
        self.assertEqual(alterado[0][0], 0)
        self.assertIsNot(original, alterado)

    def test_vazio_tem_solucao_valida(self):
        status, tabuleiro = executar([[0]*9 for _ in range(9)])
        self.assertEqual(status, SOLUCIONADO)
        self.assertTrue(tabuleiro_valido(tabuleiro))
        self.assertTrue(all(0 not in linha for linha in tabuleiro))

    def test_sem_solucao(self):
        # Consistente nas regras iniciais, mas impede preencher (0,0):
        # linha 0 já contém 1..8 e a coluna 0 contém 9.
        entrada = [
            [0,1,2,3,4,5,6,7,8],
            [9,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0],
        ]
        # A posição (0,0) não admite nenhum valor de 1 a 9.
        self.assertEqual(executar(entrada)[0], SEM_SOLUCAO)

if __name__ == '__main__':
    unittest.main()
