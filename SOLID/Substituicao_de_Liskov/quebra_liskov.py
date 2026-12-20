# quebra do principio de liskov

class Animal:
    def alimentar(self):
        print("o animal esta se alimentando...")


class Cachorro(Animal):
    def latir(self):
        print("o cachorro está latindo...")


class Peixe(Cachorro):
    def nadar(self):
        print("o peixe está nadando...")

    def latir(self):   # comportamento diferente
        raise Exception("peixe nao late!")


def verificar_animal(animal: any):
    animal.latir()


obj1 = Animal()
obj2 = Cachorro()
obj3 = Peixe()
verificar_animal(obj3)
