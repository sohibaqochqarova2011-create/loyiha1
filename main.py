class Dars:
    def init(self, fan, oqituvchi, xona):
        self.fan = fan
        self.oqituvchi = oqituvchi
        self.xona = xona
    def str(self):
        return f"{self.fan} ({self.oqituvchi}, {self.xona}-xona)"
class Sinf:
    def init(self, nomi):
        self.nomi = nomi
        self.jadval = {
            "Dushanba": [],
            "Seshanba": [],
            "Chorshanba": [],
            "Payshanba": [],
            "Juma": [],
            "Shanba": []
        }
    def dars_qoshish(self, kun, dars):
        if kun in self.jadval:
           self.jadval[kun].append(dars)
        else:
            print("Xato hafta kuni!")
    def jadvalni_chiqarish(self):
        print(f"\n--- {self.nomi}-SINF DARS JADVALI ---")
        for kun, darslar in self.jadval.items():
            print(f"\n{kun}:")
            if not darslar:
                print("  Dars yo'q")
            for i, dars in enumerate(darslar, 1):
                print(f"  {i}. {dars}")
    def faylga_yozish(self, fayl_nomi="jadval.txt"):
        with open(fayl_nomi, "w", encoding="utf-8") as f:
            f.write(f"--- {self.nomi}-SINF DARS JADVALI ---\n")
            for kun, darslar in self.jadval.items():
                f.write(f"\n{kun}:\n")
                for i, dars in enumerate(darslar, 1):
                    f.write(f"  {i}. {dars}\n")
        print(f"\n✅ Jadval '{fayl_nomi}' fayliga saqlandi!")
sinf9 = Sinf("9-A")
sinf9.dars_qoshish("Dushanba", Dars("Informatika", "Qochqarova S.", "211"))
sinf9.dars_qoshish("Dushanba", Dars("Ingliz tili", "Rustamova G.", "231"))
sinf9.dars_qoshish("Seshanba", Dars("Tarix", "Bekchanova H.", "776"))
sinf9.jadvalni_chiqarish()
sinf9.faylga_yozish()