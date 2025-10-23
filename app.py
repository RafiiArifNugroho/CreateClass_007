class persegiPanjang:
    def _init_(self, p, l):
        self.p = p
        self.l = l

    def luasPersegiPanjang(self):
        return self.p * self.l

    def kelilingPersegiPanjang(self):
        return 2 * (self.p + self.l)

    def _str_(self):
        return f"Persegi panjang dibuat dengan panjang = {self.p} dan lebar = {self.l}"

try:
    panjang = int(input("Isikan Panjang: "))
    lebar = int(input("Isikan lebar: "))

    pp = persegiPanjang(panjang, lebar)

    luas = pp.luasPersegiPanjang()
    print(f"Luas persegi panjang = {luas}")

    keliling = pp.kelilingPersegiPanjang()
    print(f"Keliling persegi panjang = {keliling}")

except ValueError:
    print("Input harus berupa angka")