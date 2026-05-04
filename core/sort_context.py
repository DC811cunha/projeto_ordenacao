from strategies.sort_strategy import SortStrategy


class SortContext:
    """
    Contexto responsável por executar a estratégia de ordenação escolhida.
    Aplica o padrão Strategy.
    """

    def __init__(self, strategy: SortStrategy):
        self.strategy = strategy

    def set_strategy(self, strategy: SortStrategy):
        self.strategy = strategy

    def execute(self, data: list, step_by_step: bool = False):
        if step_by_step:
            return self.strategy.sort_step_by_step(data)

        return self.strategy.sort(data)
