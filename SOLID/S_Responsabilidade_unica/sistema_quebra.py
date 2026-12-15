class SistemaCadastro:

    def cadastrar(self, nome: str, idade: int) -> None:
        if isinstance(nome, str) and isinstance(idade, int): # 1° respons..
            print(f"acessando banco de dados...") # 2° respons..
            print(f"cadastrar usuario {nome}, idade {idade}")
        else:
            print("dados invalidos") # 3° respons..


# Solid
# s -> responsabilidade unica
