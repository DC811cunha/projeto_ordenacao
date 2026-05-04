# Projeto de Ordenação: Diego Cunha e Sandro Marcos Machiniski

Este projeto implementa algoritmos de ordenação utilizando o padrão de projeto **Strategy**.

## Objetivo

Permitir que o usuário escolha diferentes algoritmos para ordenar uma lista de inteiros,
executando a ordenação de forma normal ou passo a passo com exibição detalhada.

## Algoritmos implementados

| Algoritmo      | Complexidade (pior) | Complexidade (melhor) | Estável |
|----------------|---------------------|-----------------------|---------|
| Bubble Sort    | O(n²)               | O(n)                  | Sim     |
| Merge Sort     | O(n log n)          | O(n log n)            | Sim     |
| Insertion Sort | O(n²)               | O(n)                  | Sim     |

## Funcionalidades

- Ordenação de lista de inteiros
- Execução normal e passo a passo
- Coleta de métricas por execução:
  - número de comparações
  - número de trocas/movimentos
  - tempo de execução
- Verificação automática de corretude (`is_sorted`)
- Garantia de que a lista original não é mutada

## Estrutura do projeto

```text
projeto_ordenacao/
├── core/
│   ├── sort_context.py      # Padrão Strategy – contexto
│   └── sort_result.py       # Dataclass com resultado e métricas
├── interface/
│   └── console_interface.py # Interface de terminal
├── strategies/
│   ├── sort_strategy.py     # Interface abstrata (ABC)
│   ├── bubble_sort.py       # Algoritmo O(n²)
│   ├── merge_sort.py        # Algoritmo O(n log n)
│   └── insertion_sort.py    # Algoritmo O(n²) – eficiente para listas quase ordenadas
├── tests/
│   └── test_sort.py
├── main.py
└── README.md
```

## Como executar

No terminal, dentro da pasta do projeto:

```bash
python main.py
```

Exemplo de sessão:

```
====== PROJETO DE ORDENAÇÃO ======
1 - Bubble Sort
2 - Merge Sort
3 - Insertion Sort
0 - Sair
Escolha o algoritmo: 2
Digite os números separados por espaço ou vírgula: 5 3 8 1 9 2
Executar passo a passo? (s/n): n

====== RESULTADO ======
Algoritmo: Merge Sort
Lista original:  [5, 3, 8, 1, 9, 2]
Lista ordenada:  [1, 2, 3, 5, 8, 9]
Ordenada corretamente: Sim
Comparações: 11
Trocas: 3
Tempo de execução: 0.00001200 segundos
```

## Como executar os testes

```bash
pip install pytest
pytest tests/
```

## Padrão Strategy

O projeto aplica o padrão **Strategy** para desacoplar os algoritmos da lógica de controle.

- `SortStrategy` (ABC) define os métodos obrigatórios: `sort` e `sort_step_by_step`.
- `BubbleSort`, `MergeSort` e `InsertionSort` implementam essa interface.
- `SortContext` recebe qualquer estratégia e delega a execução, sem conhecer o algoritmo.

```
SortContext ──uses──► SortStrategy (ABC)
                          ▲
              ┌───────────┼───────────┐
         BubbleSort   MergeSort  InsertionSort
```

## Pontos que podem ser avaliados

- Organização e separação de responsabilidades
- Aplicação correta do padrão Strategy
- Funcionamento e corretude dos algoritmos
- Coleta de métricas (comparações, trocas, tempo)
- Qualidade da execução passo a passo
- Cobertura dos testes (casos normais, bordas, consistência entre algoritmos)
- Imutabilidade da lista de entrada

## Sugestões de melhorias futuras

- Adicionar Quick Sort e Heap Sort
- Criar modo de comparação lado a lado entre algoritmos
- Exportar resultados em CSV
- Gerar gráfico de comparações por tamanho de entrada
- Adicionar suporte a ordenação de strings
- Implementar interface web ou gráfica
