from rich import print


class Artista:
    def __init__(self, tipo: str) -> None:
        self.tipo = tipo

    def apresentar_show(self) -> None:
        print(f"o {self.tipo} esta apresentando seu show...")


class Circo:
    def apresentar(self, artista: Artista) -> None:
        print("o [blue3]circo[/] esta abrindo...")
        artista.apresentar_show()
        print("o publico aplaude!!")
        print("=-=-=-=-=-=-=-=-=-=-=\n")


circo = Circo()

palhaco = Artista("[yellow]palhaco[/]")
magico = Artista("[red1]magico[/]")
malabarista = Artista("[deep_pink4]malabarista[/]")

circo.apresentar(palhaco)
circo.apresentar(malabarista)
circo.apresentar(magico)
