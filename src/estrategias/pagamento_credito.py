from .estrategia_pagamento import EstrategiaPagamento

class PagamentoCredito(EstrategiaPagamento):
    """
    Estratégia concreta de pagamento via Cartão de Crédito.
    Simula uma taxa adicional de 3% sobre o valor total.
    """

    def processar_pagamento(self, valor: float) -> None:
        taxa = valor * 0.03  # 3% de taxa
        valor_final = valor + taxa
        print(f"[PAGAMENTO CRÉDITO] Valor original: R${valor:.2f}")
        print(f"[PAGAMENTO CRÉDITO] Taxa de cartão: R${taxa:.2f}")
        print(f"[PAGAMENTO CRÉDITO] Total pago via cartão: R${valor_final:.2f}")
