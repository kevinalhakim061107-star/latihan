penumpang = ["William", "Kate", "Anderson", "Jame", "Mady"]
print(penumpang)

penumpang.append("Jones")
print(penumpang)

penumpang[2] = "Grace"
print(penumpang)

cek_Thompson = penumpang in ["Thompson"]
print(cek_Thompson)

penumpang = sorted(penumpang)
print(penumpang)

for nama in penumpang:
    print(nama)

penumpang.clear()
print(penumpang)