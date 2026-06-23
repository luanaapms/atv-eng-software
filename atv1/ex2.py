class Produto:
    def __init__(self, nome: str, preco: float):
        self.nome = nome
        self.__preco = preco  

    @property
    def preco(self) -> float:
        return self.__preco

    def __repr__(self):
        return f"Produto('{self.nome}', R${self.__preco:.2f})"


class ItemPedido:
    def __init__(self, produto: Produto, quantidade: int):
        self.produto = produto
        self.quantidade = quantidade

    def subtotal(self) -> float:
        return self.produto.preco * self.quantidade

    def __repr__(self):
        return (
            f"ItemPedido(produto='{self.produto.nome}', "
            f"qtd={self.quantidade}, subtotal=R${self.subtotal():.2f})"
        )


if __name__ == "__main__":
    p1 = Produto("Notebook", 3500.00)
    p2 = Produto("Mouse", 150.00)

    item1 = ItemPedido(p1, 2)
    item2 = ItemPedido(p2, 3)

    print(item1)
    print(item2)
    print(f"Total do pedido: R${item1.subtotal() + item2.subtotal():.2f}")