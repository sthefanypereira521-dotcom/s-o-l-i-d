class Ave:
    def mover(self):
        return "A ave se move"


class AveQueVoa(Ave):
    def mover(self):
        return "A ave voa"


class Pinguim(Ave):
    def mover(self):
        return "O pinguim nada"


def fazer_mover(ave: Ave):
    print(ave.mover())


fazer_mover(AveQueVoa())  
fazer_mover(Pinguim())    
