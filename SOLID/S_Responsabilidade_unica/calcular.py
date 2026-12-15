class CalculadoraDePedido:
    def total(self, itens):
        return sum(item["preco"] * item["quantidade"] for item in itens)


class RepositorioDePedido:
    def salvar(self, pedido):
        print("Pedido salvo no banco")


class Notificador:
    def enviar_confirmacao(self, email):
        print(f"Confirmação enviada para {email}")


if __name__ == "__main__":

    calculadora = CalculadoraDePedido()

    itens = [
        {"preco": 100, "quantidade": 2}
    ]

    print(calculadora.total(itens), "reais")

    repositorio = RepositorioDePedido()
    repositorio.salvar("pedido")

    notificacao = Notificador()
    notificacao.enviar_confirmacao("ana@email.com")
