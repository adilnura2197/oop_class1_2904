class Kitob:
    def __init__(self, nom, muallif, narx):
        self.nom = nom
        self.muallif = muallif
        self.narx = narx

    def malumot(self):
        print(f"Nomi: {self.nom}")
        print(f"Muallif: {self.muallif}")
        print(f"Narx: {self.narx}")

    def narx_ozgartir(self, toza):
        if toza > 0:
            self.narx = toza
        else:
            print(f"Xatolik, narx manfiy")


k1 = Kitob("O'tkan kunlar", "Abdulla Qodiriy", 50000)
k1.malumot()
print()
k1.narx_ozgartir(45000)
k1.malumot()
