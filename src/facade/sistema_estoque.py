class SistemaEstoque:
    """
    Subsistema responsável pelo controle de estoque.
    """

    def verificar_disponibilidade(self, produto: str) -> bool:
        """Simula a verificação de estoque de um produto."""
        print(f"[ESTOQUE] Verificando disponibilidade de '{produto}'...")
        return True  # Simula que o produto está disponível

    def reservar_produto(self, produto: str) -> None:
        """Simula a reserva do produto no estoque."""
        print(f"[ESTOQUE] Produto '{produto}' reservado com sucesso.")
