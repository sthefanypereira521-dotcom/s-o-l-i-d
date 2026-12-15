class SistemaCadastro:

    def cadastrar(self, nome: str, idade: int) -> None:
        if self.__validar_input(nome, idade):
            self.__registrar_usuario(nome, idade)
        else:
            self.__error()

    def __validar_input(self, nome: str, idade: int) -> bool:
        return isinstance(nome, str) and isinstance(idade, int)

    def __registrar_usuario(self, nome: str, idade: int) -> None:
        print(f"acessando banco de dados...")
        print(f"cadastrar usuario {nome}, idade {idade}")

    def __error(self) -> None:
        print("dados invalidos")

    def boasVindas(self, nome: str) -> None:
        print(f"seja bem vindo {nome} ")


sistema = SistemaCadastro()
sistema.cadastrar("ana", 23)
sistema.boasVindas("ana")
