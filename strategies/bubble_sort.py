import time
from core.sort_result import SortResult
from strategies.sort_strategy import SortStrategy


class BubbleSort(SortStrategy):
    """
    Algoritmo Bubble Sort.
    Compara pares adjacentes e os troca enquanto estiverem fora de ordem.
    Complexidade: O(n²) no pior e médio caso, O(n) com otimização no melhor caso.
    """

    def sort(self, data: list) -> SortResult:
        start_time = time.perf_counter()
        arr = data[:]
        comparisons = 0
        swaps = 0
        n = len(arr)

        for i in range(n - 1):
            swapped = False
            for j in range(n - 1 - i):
                comparisons += 1
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    swaps += 1
                    swapped = True
            if not swapped:
                break  # lista já ordenada

        end_time = time.perf_counter()
        return SortResult("Bubble Sort", data[:], arr, comparisons, swaps, end_time - start_time)

    def sort_step_by_step(self, data: list) -> SortResult:
        start_time = time.perf_counter()
        arr = data[:]
        comparisons = 0
        swaps = 0
        n = len(arr)

        print("\n--- Execução passo a passo: Bubble Sort ---")
        print(f"Lista inicial: {arr}")

        for i in range(n - 1):
            print(f"\n[Passagem {i + 1}]")
            swapped = False
            for j in range(n - 1 - i):
                comparisons += 1
                print(f"  Comparando arr[{j}]={arr[j]} com arr[{j+1}]={arr[j+1]}", end="")
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    swaps += 1
                    swapped = True
                    print(f"  → Troca! Lista: {arr}")
                else:
                    print(f"  → Sem troca.")
            if not swapped:
                print("  Nenhuma troca nesta passagem. Lista já ordenada. Encerrando.")
                break

        print(f"\nLista final ordenada: {arr}")
        end_time = time.perf_counter()
        return SortResult("Bubble Sort", data[:], arr, comparisons, swaps, end_time - start_time)
