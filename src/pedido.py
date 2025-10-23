from .decorators.custo_base import CustoBase

class Pedido(CustoBase):
    """
    Classe que representa um pedido no sistema.
    Atua como o 'Contexto' das estratégias e base para os decorators.
    """

    def __init__(self, id_pedido: int, produto: str, valor_base: float, distancia_km: float):
        self.id_pedido = id_pedido
        self.produto = produto
        self.valor_base = valor_base
        self.distancia_km = distancia_km

    def calcular_valor(self) -> float:
        """Retorna o valor base do pedido (sem descontos nem taxas)."""
        return self.valor_base

    def __str__(self) -> str:
        return f"Pedido #{self.id_pedido} - Produto: {self.produto} - Valor base: R${self.valor_base:.2f}"
