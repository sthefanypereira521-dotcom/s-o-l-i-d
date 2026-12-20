from abc import ABC, abstractmethod


class CLT(ABC):

    @abstractmethod
    def trabalhar(self) -> None: pass

    @abstractmethod
    def ir_pra_casa(self) -> None: pass

    @abstractmethod
    def consultar_beneficios(self) -> None: pass


class TrabalhadorTemporario(ABC):

    @abstractmethod
    def trabalhar(self) -> None: pass

    @abstractmethod
    def ir_pra_casa(self) -> None: pass


class Professor(CLT):
    def trabalhar(self) -> None:
        print("o professor esta dando sua aula...")

    def ir_pra_casa(self) -> None:
        print("o professor esta indo pra casa...")

    def consultar_beneficios(self) -> None:
        print("consultando  beneficios do professor...")


class ProfessorSubstituto(TrabalhadorTemporario):
    def trabalhar(self) -> None:
        print("o professor substituto esta dando sua aula...")

    def ir_pra_casa(self) -> None:
        print("o professor substituto esta indo pra casa...")


if __name__ == "__main__":

    p1 = Professor()
    p1.trabalhar()
    p1.ir_pra_casa()
    p1.consultar_beneficios()

    print()

    p2 = ProfessorSubstituto()
    p2.trabalhar()
    p2.ir_pra_casa()
