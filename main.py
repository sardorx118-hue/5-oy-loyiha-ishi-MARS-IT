#OOP dan Loyiha ishi
#12.Uy qurilmalari(chiroq,konditsioner,eshik qulfi) uchun boshqaruv tizimi

class Boshqaruv:
    def __init__(self,name):
        self.name=name
        self.status=False
    def turn_on(self):
        self.status=True
        return f"Chiroq yoqildi"
    def turn_off(self):
        self.status=False
        return f"Chiroq o'chirildi"
    def tr(self):
        return f"Nomi:{self.name}"
bosh1=Boshqaruv("Chiroq")
print(bosh1.tr())
print(bosh1.turn_off())
print(bosh1.turn_on())

class Chiroq(Boshqaruv):
    def __init__(self, name):
        super().__init__(name)
    def tr(self,brightness=20):
        return f"Chiroqning nomi:{self.name} va yorug'ligi:{brightness} gradus"
li1=Chiroq("Modern LED")
print(li1.tr())

class Konditsioner(Boshqaruv):
    def __init__(self, name):
        super().__init__(name)
    def tr(self,temp=15):
        return f"Konditsionerning nomi:{self.name} va temperaturasi:{temp}"
kon1=Konditsioner("Sitronic white 24")
print(kon1.tr())

class Eshik_qulfi(Boshqaruv):
    def __init__(self, name):
        super().__init__(name)
    def lock(self):
        self.lock=False
        return f"Eshik yopiq"
    def unlock(self):
        self.unlock=True
        return f"Eshik ochiq"
    def tr(self,key_to_unlock="Key200"):
        return f"Eshik qulfining nomi:{self.name} va eshikni ochish uchun kalit:{key_to_unlock} kaliti ishlatsa bo'ladi"
esh1=Eshik_qulfi("Metal Security Door lock")
print(esh1.tr())
print(esh1.lock())
print(esh1.unlock())