from abc import ABC, abstractmethod

class EstrategiaFrete(ABC):
    """
    Interface base para as estratégias de frete.
    Cada tipo de frete deve implementar o método calcular_frete.
    """

    @abstractmethod
    def calcular_frete(self, distancia_km: float) -> float:
        """Calcula o custo do frete com base na distância."""
        pass
