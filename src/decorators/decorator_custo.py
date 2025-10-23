from .custo_base import CustoBase

class DecoratorCusto(CustoBase):
    """
    Classe base para os Decorators de custo.
    Todos os decoradores concretos (como desconto e taxa)
    vão herdar desta classe.
    """

    def __init__(self, componente: CustoBase):
        self._componente = componente

    def calcular_valor(self) -> float:
        """Por padrão, apenas delega o cálculo ao componente interno."""
        return self._componente.calcular_valor()
