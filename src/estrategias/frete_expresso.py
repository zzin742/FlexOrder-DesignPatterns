from .estrategia_frete import EstrategiaFrete

class FreteExpresso(EstrategiaFrete):
    """
    Estratégia concreta para frete expresso.
    Calcula o frete com base em um valor maior por quilômetro,
    simulando um serviço mais rápido.
    """

    def calcular_frete(self, distancia_km: float) -> float:
        valor_por_km = 3.0  # R$ 3,00 por km
        custo_total = distancia_km * valor_por_km
        print(f"[FRETE EXPRESSO] Distância: {distancia_km} km | Custo: R${custo_total:.2f}")
        return custo_total
