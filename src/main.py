from estrategias.pagamento_pix import PagamentoPix
from estrategias.pagamento_credito import PagamentoCredito
from estrategias.frete_normal import FreteNormal
from estrategias.frete_expresso import FreteExpresso
from decorators.desconto_pix import DescontoPix
from decorators.taxa_embalagem import TaxaEmbalagemPresente
from pedido import Pedido
from facade.checkout_facade import CheckoutFacade


def main():
    print("\n=== SISTEMA DE PROCESSAMENTO DE PEDIDOS (FLEXORDER) ===\n")

    # Criar um pedido base
    pedido = Pedido(id_pedido=1, produto="Notebook Lenovo", valor_base=3500.0, distancia_km=25)

    # Aplicar decorators (desconto PIX e taxa de embalagem)
    pedido_com_desconto = DescontoPix(pedido)
    pedido_com_embalagem = TaxaEmbalagemPresente(pedido_com_desconto)

    # Escolher estratégias de pagamento e frete
    estrategia_pagamento = PagamentoPix()       # ou PagamentoCredito()
    estrategia_frete = FreteExpresso()          # ou FreteNormal()

    # Criar a fachada de checkout
    checkout = CheckoutFacade(estrategia_pagamento, estrategia_frete)

    # Calcular valor total do pedido decorado
    valor_final = pedido_com_embalagem.calcular_valor()

    # Executar o checkout completo
    checkout.concluir_transacao(
        pedido_id=pedido.id_pedido,
        produto=pedido.produto,
        valor_base=valor_final,
        distancia_km=pedido.distancia_km
    )


if __name__ == "__main__":
    main()
