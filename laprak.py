hari_pertama= {"keju", "tepung", "garam", "gula", "coklat"}
hari_kedua= {"garam", "gula", "coklat", "kecap"}

print(hari_pertama.union(hari_kedua))
hari_kedua.add("keju")
print(hari_pertama.intersection(hari_kedua))
print(hari_pertama.difference(hari_kedua))
hari_pertama.remove("garam")
print(hari_kedua.difference(hari_pertama))
print(hari_pertama.symmetric_difference(hari_kedua))
print(hari_pertama)
print(hari_kedua)

