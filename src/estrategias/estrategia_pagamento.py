from abc import ABC, abstractmethod

class EstrategiaPagamento(ABC):
    """
    Interface base para as estratégias de pagamento.
    Cada forma de pagamento deve implementar o método processar_pagamento.
    """

    @abstractmethod
    def processar_pagamento(self, valor: float) -> None:
        """Processa o pagamento de um pedido."""
        pass
