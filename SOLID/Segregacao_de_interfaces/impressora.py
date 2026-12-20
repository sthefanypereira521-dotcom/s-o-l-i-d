from abc import ABC, abstractmethod


class Imprimivel(ABC):
    @abstractmethod
    def imprimir(self):
        pass


class Digitalizavel(ABC):
    @abstractmethod
    def digitalizar(self):
        pass


class ImpressoraSimples(Imprimivel):
    def imprimir(self):
        print("Imprimindo")


class Multifuncional(Imprimivel, Digitalizavel):
    def imprimir(self):
        print("Imprimindo")

    def digitalizar(self):
        print("Digitalizando")


if __name__ == "__main__":

    simples = ImpressoraSimples()
    simples.imprimir()

    print()

    multifuncional = Multifuncional()
    multifuncional.imprimir()
    multifuncional.digitalizar()
