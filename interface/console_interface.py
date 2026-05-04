from core.sort_context import SortContext
from strategies.bubble_sort import BubbleSort
from strategies.merge_sort import MergeSort
from strategies.insertion_sort import InsertionSort


class ConsoleInterface:
    """
    Interface via terminal para interação com o usuário.
    """

    def __init__(self):
        self.algorithms = {
            "1": BubbleSort(),
            "2": MergeSort(),
            "3": InsertionSort(),
        }

    def show_menu(self):
        print("\n====== PROJETO DE ORDENAÇÃO ======")
        print("1 - Bubble Sort")
        print("2 - Merge Sort")
        print("3 - Insertion Sort")
        print("0 - Sair")

    def _parse_input(self, raw: str) -> list:
        """Converte string 'a b c' ou 'a,b,c' em lista de inteiros."""
        raw = raw.replace(",", " ")
        tokens = raw.split()
        return [int(t) for t in tokens]

    def run(self):
        while True:
            self.show_menu()
            option = input("Escolha o algoritmo: ").strip()

            if option == "0":
                print("Encerrando o programa...")
                break

            if option not in self.algorithms:
                print("Opção inválida.")
                continue

            try:
                raw = input("Digite os números separados por espaço ou vírgula: ")
                data = self._parse_input(raw)
            except ValueError:
                print("Entrada inválida. Use apenas números inteiros.")
                continue

            step = input("Executar passo a passo? (s/n): ").strip().lower() == "s"

            context = SortContext(self.algorithms[option])
            result = context.execute(data, step_by_step=step)

            print("\n====== RESULTADO ======")
            print(result.summary())
