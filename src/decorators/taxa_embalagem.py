from .decorator_custo import DecoratorCusto

class TaxaEmbalagemPresente(DecoratorCusto):
    """
    Decorator concreto que adiciona uma taxa fixa de embalagem para presente.
    """

    def calcular_valor(self) -> float:
        valor_base = self._componente.calcular_valor()
        taxa_embalagem = 10.0  # R$ 10,00 fixos pela embalagem
        valor_final = valor_base + taxa_embalagem
        print(f"[EMBALAGEM PRESENTE] Valor base: R${valor_base:.2f} | Taxa: R${taxa_embalagem:.2f}")
        return valor_final
