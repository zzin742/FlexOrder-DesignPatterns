from ..estrategias.estrategia_pagamento import EstrategiaPagamento
from ..estrategias.estrategia_frete import EstrategiaFrete
from .sistema_estoque import SistemaEstoque
from .gerador_nota_fiscal import GeradorNotaFiscal

class CheckoutFacade:
    """
    Fachada principal do sistema de checkout.
    Ela orquestra todo o processo: estoque, frete, pagamento e nota fiscal.
    """

    def __init__(self, estrategia_pagamento: EstrategiaPagamento, estrategia_frete: EstrategiaFrete):
        self._estoque = SistemaEstoque()
        self._nota_fiscal = GeradorNotaFiscal()
        self._estrategia_pagamento = estrategia_pagamento
        self._estrategia_frete = estrategia_frete

    def concluir_transacao(self, pedido_id: int, produto: str, valor_base: float, distancia_km: float) -> None:
        """Executa todo o fluxo de checkout de forma simplificada."""

        print("\n=== INICIANDO CHECKOUT ===")

        # 1️⃣ Verificar e reservar estoque
        if not self._estoque.verificar_disponibilidade(produto):
            print("[CHECKOUT] Produto indisponível. Operação cancelada.")
            return
        self._estoque.reservar_produto(produto)

        # 2️⃣ Calcular frete
        valor_frete = self._estrategia_frete.calcular_frete(distancia_km)

        # 3️⃣ Calcular valor total com frete
        valor_total = valor_base + valor_frete
        print(f"[CHECKOUT] Valor total com frete: R${valor_total:.2f}")

        # 4️⃣ Processar pagamento
        self._estrategia_pagamento.processar_pagamento(valor_total)

        # 5️⃣ Gerar nota fiscal
        self._nota_fiscal.gerar(pedido_id, valor_total)

        print("=== CHECKOUT FINALIZADO ===\n")
