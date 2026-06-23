class Produto:
    def __init__(self, nome: str, preco: float):
        self.nome = nome
        self.__preco = preco

    @property
    def preco(self) -> float:
        return self.__preco


class ItemPedido:
    def __init__(self, produto: Produto, quantidade: int):
        self.produto = produto
        self.quantidade = quantidade

    def subtotal(self) -> float:
        return self.produto.preco * self.quantidade


class Pedido:
    STATUS_VALIDOS = ("aguardando", "em_processamento", "enviado", "cancelado")

    def __init__(self, numero: int):
        self.numero = numero
        self.__status = "aguardando"
        self.__itens: list[ItemPedido] = []

    @property
    def status(self) -> str:
        return self.__status

    def atualizar_status(self, novo_status: str):
        if novo_status not in self.STATUS_VALIDOS:
            raise ValueError(
                f"Status inválido: '{novo_status}'. "
                f"Valores aceitos: {self.STATUS_VALIDOS}"
            )
        self.__status = novo_status

    def adicionar_item(self, item: ItemPedido):
        if self.__status != "aguardando":
            raise RuntimeError("Não é possível adicionar itens a um pedido já processado.")
        self.__itens.append(item)

    def total(self) -> float:
        return sum(item.subtotal() for item in self.__itens)

    def __repr__(self):
        return (
            f"Pedido(nº{self.numero}, status='{self.__status}', "
            f"total=R${self.total():.2f})"
        )


if __name__ == "__main__":
    pedido = Pedido(1001)
    pedido.adicionar_item(ItemPedido(Produto("Teclado", 250.00), 1))
    pedido.adicionar_item(ItemPedido(Produto("Monitor", 1200.00), 2))

    print(pedido)
    pedido.atualizar_status("em_processamento")
    print(f"Status: {pedido.status}")
    pedido.atualizar_status("enviado")
    print(f"Status: {pedido.status}")

    try:
        pedido.atualizar_status("voando")
    except ValueError as e:
        print(f"Erro esperado: {e}")