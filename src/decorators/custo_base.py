from abc import ABC, abstractmethod

class CustoBase(ABC):
    """
    Interface base para o cálculo do valor total de um pedido.
    O Decorator vai se basear nesta interface para adicionar
    novas funcionalidades (como descontos e taxas).
    """

    @abstractmethod
    def calcular_valor(self) -> float:
        """Calcula o valor total do pedido."""
        pass
