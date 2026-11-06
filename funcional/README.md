# Sudoku 9×9 — Etapa 06 (paradigma funcional)

**Etapa:** `[P4-ETAPA-06]`  
**Linguagem:** Python 3.10 ou superior  
**Arquivos:** `sudoku.py`, `test_sudoku.py`, `reflexao.md`.

## Execução

A partir da pasta `funcional/`:

```bash
python sudoku.py
```

Resultado esperado: `SOLUCIONADO`, seguido de um Sudoku completo.

## Testes

```bash
python -m unittest discover -s . -p 'test_sudoku.py' -v
```

Os testes cobrem resolução, tabuleiro já resolvido, entradas inválidas, tabuleiro inválido, ausência de solução, tabuleiro vazio e preservação do estado original. São **10 testes automatizados**; não substituem automaticamente todos os casos documentados na Etapa 02.

## Contrato

Entrada: lista de 9 listas, cada uma com 9 inteiros de 0 a 9 (`0` indica vazio). Saída de `executar(valores)`: tupla `(status, tabuleiro_ou_None)`, com status `SOLUCIONADO`, `JA_RESOLVIDO`, `TABULEIRO_INVALIDO`, `ENTRADA_INVALIDA` ou `SEM_SOLUCAO`. O tabuleiro retornado, quando existe, é uma tupla de tuplas imutável.

## Estrutura e decisões

- `entrada_valida` valida a estrutura antes da conversão.
- `congelar` converte listas para tuplas, sem alterar a entrada.
- `tabuleiro_valido` combina três predicados de validação por uma função de alta ordem.
- `com_valor` cria um novo tabuleiro para cada tentativa.
- `resolver` faz backtracking recursivo sem mutação e sem desfazer atribuições.
- `primeira_solucao` recebe uma função como argumento para explorar candidatos.
- `executar` é o núcleo sem operações de entrada/saída; `main` é responsável pela impressão.

Leia `reflexao.md` para a explicação dos conceitos exigidos na etapa.

## Git

O enunciado apresenta `[P4-ETAPA-06]` como identificação da etapa. Para criar uma tag Git, use `P4-ETAPA-06`, sem colchetes, pois colchetes não são válidos em nomes de refs Git.
