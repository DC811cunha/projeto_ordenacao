from abc import ABC, abstractmethod
from core.sort_result import SortResult


class SortStrategy(ABC):
    """
    Interface base para todos os algoritmos de ordenação.
    Todas as estratégias devem implementar sort e sort_step_by_step.
    """

    @abstractmethod
    def sort(self, data: list) -> SortResult:
        pass

    @abstractmethod
    def sort_step_by_step(self, data: list) -> SortResult:
        pass
