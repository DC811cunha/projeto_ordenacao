import time
from core.sort_result import SortResult
from strategies.sort_strategy import SortStrategy


class InsertionSort(SortStrategy):
    """
    Algoritmo Insertion Sort.
    Constrói a lista ordenada um elemento de cada vez, inserindo cada novo
    elemento na posição correta dentre os já ordenados.
    Complexidade: O(n²) pior caso, O(n) melhor caso (lista quase ordenada).
    """

    def sort(self, data: list) -> SortResult:
        start_time = time.perf_counter()
        arr = data[:]
        comparisons = 0
        swaps = 0

        for i in range(1, len(arr)):
            key = arr[i]
            j = i - 1
            while j >= 0:
                comparisons += 1
                if arr[j] > key:
                    arr[j + 1] = arr[j]
                    swaps += 1
                    j -= 1
                else:
                    break
            arr[j + 1] = key

        end_time = time.perf_counter()
        return SortResult("Insertion Sort", data[:], arr, comparisons, swaps, end_time - start_time)

    def sort_step_by_step(self, data: list) -> SortResult:
        start_time = time.perf_counter()
        arr = data[:]
        comparisons = 0
        swaps = 0

        print("\n--- Execução passo a passo: Insertion Sort ---")
        print(f"Lista inicial: {arr}")

        for i in range(1, len(arr)):
            key = arr[i]
            j = i - 1
            print(f"\n[Passo {i}] Inserindo elemento chave = {key}")
            print(f"  Parte já ordenada: {arr[:i]}")

            while j >= 0:
                comparisons += 1
                print(f"  Comparando arr[{j}]={arr[j]} > {key}?", end="")
                if arr[j] > key:
                    arr[j + 1] = arr[j]
                    swaps += 1
                    print(f"  Sim → desloca {arr[j]} para a direita. Lista: {arr}")
                    j -= 1
                else:
                    print(f"  Não → posição encontrada.")
                    break

            arr[j + 1] = key
            print(f"  Inseriu {key} na posição {j + 1}. Lista: {arr}")

        print(f"\nLista final ordenada: {arr}")
        end_time = time.perf_counter()
        return SortResult("Insertion Sort", data[:], arr, comparisons, swaps, end_time - start_time)
