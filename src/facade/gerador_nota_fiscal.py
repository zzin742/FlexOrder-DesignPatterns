class GeradorNotaFiscal:
    """
    Subsistema responsável por gerar a nota fiscal do pedido.
    """

    def gerar(self, pedido_id: int, valor_total: float) -> None:
        """Simula a geração de uma nota fiscal simples."""
        print(f"[NOTA FISCAL] Pedido #{pedido_id} - Valor Total: R${valor_total:.2f}")
        print(f"[NOTA FISCAL] Nota fiscal gerada com sucesso!\n")
