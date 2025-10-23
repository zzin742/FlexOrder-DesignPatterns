from .estrategia_pagamento import EstrategiaPagamento

class PagamentoPix(EstrategiaPagamento):
    """
    Estratégia concreta de pagamento via PIX.
    Aplica um pequeno desconto para simular taxa reduzida.
    """

    def processar_pagamento(self, valor: float) -> None:
        desconto = valor * 0.05  # 5% de desconto
        valor_final = valor - desconto
        print(f"[PAGAMENTO PIX] Valor original: R${valor:.2f}")
        print(f"[PAGAMENTO PIX] Desconto aplicado: R${desconto:.2f}")
        print(f"[PAGAMENTO PIX] Total pago via PIX: R${valor_final:.2f}")
