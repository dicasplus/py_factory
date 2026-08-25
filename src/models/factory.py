class ItemFactory:
    def __init__(self, nome: str, quantidade: int, preco_unitario: float):
        self.nome = nome
        self.quantidade = quantidade
        self.preco_unitario = preco_unitario

    def valor_total_bruto(self) -> float:
        """Calcula o valor bruto do item sem regras complexas."""
        return self.quantidade * self.preco_unitario

    def __repr__(self):
        return f"<ItemFactory(nome='{self.nome}', qtd={self.quantidade})>"