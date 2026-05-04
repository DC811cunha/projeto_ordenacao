import time
from core.sort_result import SortResult
from strategies.sort_strategy import SortStrategy


class MergeSort(SortStrategy):
    """
    Algoritmo Merge Sort (divisão e conquista).
    Divide a lista recursivamente e mescla as sublistas já ordenadas.
    Complexidade: O(n log n) em todos os casos.
    """

    def _merge(self, arr: list, left: int, mid: int, right: int,
               comparisons: list, swaps: list) -> None:
        """Mescla duas sublistas ordenadas em arr[left..right]."""
        left_part = arr[left:mid + 1]
        right_part = arr[mid + 1:right + 1]

        i = j = 0
        k = left

        while i < len(left_part) and j < len(right_part):
            comparisons[0] += 1
            if left_part[i] <= right_part[j]:
                arr[k] = left_part[i]
                i += 1
            else:
                arr[k] = right_part[j]
                j += 1
                swaps[0] += 1   # cada elemento movido da partição direita é uma "troca"
            k += 1

        while i < len(left_part):
            arr[k] = left_part[i]
            i += 1
            k += 1

        while j < len(right_part):
            arr[k] = right_part[j]
            j += 1
            k += 1

    def _merge_sort(self, arr: list, left: int, right: int,
                    comparisons: list, swaps: list) -> None:
        if left >= right:
            return
        mid = (left + right) // 2
        self._merge_sort(arr, left, mid, comparisons, swaps)
        self._merge_sort(arr, mid + 1, right, comparisons, swaps)
        self._merge(arr, left, mid, right, comparisons, swaps)

    def sort(self, data: list) -> SortResult:
        start_time = time.perf_counter()
        arr = data[:]
        comparisons = [0]
        swaps = [0]

        if len(arr) > 1:
            self._merge_sort(arr, 0, len(arr) - 1, comparisons, swaps)

        end_time = time.perf_counter()
        return SortResult("Merge Sort", data[:], arr, comparisons[0], swaps[0], end_time - start_time)

    # ── passo a passo ────────────────────────────────────────────

    def _merge_verbose(self, arr: list, left: int, mid: int, right: int,
                       comparisons: list, swaps: list, depth: int) -> None:
        indent = "  " * depth
        left_part = arr[left:mid + 1]
        right_part = arr[mid + 1:right + 1]
        print(f"{indent}Mesclando {left_part} + {right_part}")

        i = j = 0
        k = left

        while i < len(left_part) and j < len(right_part):
            comparisons[0] += 1
            print(f"{indent}  Comparando {left_part[i]} ≤ {right_part[j]}?", end="")
            if left_part[i] <= right_part[j]:
                print(f"  Sim → insere {left_part[i]}")
                arr[k] = left_part[i]
                i += 1
            else:
                print(f"  Não → insere {right_part[j]}")
                arr[k] = right_part[j]
                j += 1
                swaps[0] += 1
            k += 1

        while i < len(left_part):
            arr[k] = left_part[i]; i += 1; k += 1
        while j < len(right_part):
            arr[k] = right_part[j]; j += 1; k += 1

        print(f"{indent}Resultado parcial: {arr[left:right + 1]}")

    def _merge_sort_verbose(self, arr: list, left: int, right: int,
                            comparisons: list, swaps: list, depth: int) -> None:
        indent = "  " * depth
        if left >= right:
            print(f"{indent}Sublista unitária [{arr[left]}] — base da recursão")
            return
        mid = (left + right) // 2
        print(f"{indent}Dividindo {arr[left:right + 1]} → [{arr[left:mid + 1]}] e [{arr[mid + 1:right + 1]}]")
        self._merge_sort_verbose(arr, left, mid, comparisons, swaps, depth + 1)
        self._merge_sort_verbose(arr, mid + 1, right, comparisons, swaps, depth + 1)
        self._merge_verbose(arr, left, mid, right, comparisons, swaps, depth)

    def sort_step_by_step(self, data: list) -> SortResult:
        start_time = time.perf_counter()
        arr = data[:]
        comparisons = [0]
        swaps = [0]

        print("\n--- Execução passo a passo: Merge Sort ---")
        print(f"Lista inicial: {arr}\n")

        if len(arr) > 1:
            self._merge_sort_verbose(arr, 0, len(arr) - 1, comparisons, swaps, depth=0)

        print(f"\nLista final ordenada: {arr}")
        end_time = time.perf_counter()
        return SortResult("Merge Sort", data[:], arr, comparisons[0], swaps[0], end_time - start_time)
