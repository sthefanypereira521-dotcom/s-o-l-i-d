class Celular:
    def __init__(self, modelo: str) -> None:
        self.modelo = modelo

    def enviar_mensagem(self, mensagem: str) -> None:
        print(f"enviando mensagem: {mensagem}")

    def abrir_emails(self) -> None:
        print("abrindo os emails...")

    def abrir_instagram(self) -> None:
        print(f"abrindo o insta e")
        self.enviar_mensagem("boa noite")


class Pessoa:
    def __init__(self, celular: Celular) -> None:
        self.celular = celular


    def Pedir_pizza(self) -> None:
        print("pedindo a pizza...")
        print("escolhendo sabor...")
        self.celular.enviar_mensagem("quero uma de carabreza!")   
        print("aguardando")
            



android = Celular("sansung a14")
iphone = Celular("iphone 16")

mateus = Pessoa(android)
bia =  Pessoa(iphone)

mateus.Pedir_pizza()

print()

bia.celular.abrir_instagram()