from .estrategia_frete import EstrategiaFrete

class FreteNormal(EstrategiaFrete):
    """
    Estratégia concreta para frete normal.
    Calcula o frete com base em um custo fixo por quilômetro.
    """

    def calcular_frete(self, distancia_km: float) -> float:
        valor_por_km = 1.5  # R$ 1,50 por km
        custo_total = distancia_km * valor_por_km
        print(f"[FRETE NORMAL] Distância: {distancia_km} km | Custo: R${custo_total:.2f}")
        return custo_total
