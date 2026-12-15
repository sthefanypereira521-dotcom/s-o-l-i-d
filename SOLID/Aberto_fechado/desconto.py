from abc import ABC, abstractmethod


class Desconto(ABC):
    @abstractmethod
    def aplicar(self, valor):
        pass


class DescontoDeNatal(Desconto):
    def aplicar(self, valor):
        return valor * 0.10


class DescontoDeClienteFiel(Desconto):
    def aplicar(self, valor):
        return valor * 0.15


def calcular_preco(valor, desconto: Desconto):
    return valor - desconto.aplicar(valor)


print(f"aplicando desconto....")
print(calcular_preco(30 , DescontoDeClienteFiel()))



