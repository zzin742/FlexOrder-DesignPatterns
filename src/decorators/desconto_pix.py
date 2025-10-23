from .decorator_custo import DecoratorCusto

class DescontoPix(DecoratorCusto):
    """
    Decorator concreto que aplica um desconto de 5%
    sobre o valor total do pedido.
    """

    def calcular_valor(self) -> float:
        valor_base = self._componente.calcular_valor()
        desconto = valor_base * 0.05
        valor_final = valor_base - desconto
        print(f"[DESCONTO PIX] Valor original: R${valor_base:.2f} | Desconto: R${desconto:.2f}")
        return valor_final
