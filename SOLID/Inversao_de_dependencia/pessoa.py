from typing import Protocol


class Mensageiro(Protocol):
    def enviar_mensagem(self, mensagem: str) -> None:
        ...


class Celular:
    def enviar_mensagem(self, mensagem: str) -> None:
        print(f"Enviando pelo celular: {mensagem}")


class Pessoa:
    def __init__(self, mensageiro: Mensageiro) -> None:
        self.mensageiro = mensageiro

    def pedir_pizza(self) -> None:
        self.mensageiro.enviar_mensagem("Quero uma pizza de calabresa!")


celular = Celular()
mateus = Pessoa(celular)
mateus.pedir_pizza()
