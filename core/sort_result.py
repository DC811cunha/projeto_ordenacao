from dataclasses import dataclass, field
from typing import List


@dataclass
class SortResult:
    """
    Classe responsável por armazenar o resultado de uma ordenação.
    """
    algorithm_name: str
    original_list: List[int]
    sorted_list: List[int]
    comparisons: int
    swaps: int
    execution_time: float

    def is_sorted(self) -> bool:
        return self.sorted_list == sorted(self.sorted_list)

    def summary(self) -> str:
        return (
            f"Algoritmo: {self.algorithm_name}\n"
            f"Lista original:  {self.original_list}\n"
            f"Lista ordenada:  {self.sorted_list}\n"
            f"Ordenada corretamente: {'Sim' if self.is_sorted() else 'Não'}\n"
            f"Comparações: {self.comparisons}\n"
            f"Trocas: {self.swaps}\n"
            f"Tempo de execução: {self.execution_time:.8f} segundos"
        )
