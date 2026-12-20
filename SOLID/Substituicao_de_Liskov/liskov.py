from abc import ABC, abstractmethod


class ConnectionDB(ABC):


    @abstractmethod
    def conectar(self) -> None:
        pass

    @abstractmethod
    def select(self) -> None:
        pass


class SqlRepository(ConnectionDB):
    def conectar(self) -> None:
        print("Conectando ao banco SQL...")

    def select(self) -> None:
        print("Buscando dados no banco SQL...")


class PostGresRepository(ConnectionDB):
    def conectar(self) -> None:
        print("Conectando ao banco PostgreSQL...")

    def select(self) -> None:
        print("Buscando dados no banco PostgreSQL...")


class MongoDbRepository(ConnectionDB):
    def conectar(self) -> None:
        print("Conectando ao MongoDB...")

    def select(self) -> None:
        print("Buscando dados no MongoDB...")


def consultar_banco(repositorio: ConnectionDB) -> None:
    """Usa qualquer repositório que cumpra o contrato ConnectionDB."""
    repositorio.conectar()
    repositorio.select()


if __name__ == "__main__":
    repositorios = [
        SqlRepository(),
        PostGresRepository(),
        MongoDbRepository(),
    ]

    for repositorio in repositorios:
        consultar_banco(repositorio)
        print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=")
