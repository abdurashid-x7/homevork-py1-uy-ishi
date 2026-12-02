# 5-MASALA: Mahsulot narxini ajratib olish

# "Noutbuk - 8500000 som" ko'rinishidagi matn berilgan. Matndan faqat narx qismi ajratib olinsin, songa aylantirilsin va agar narx 5000000 so'mdan katta bo'lsa - "Qimmat mahsulot", aks holda "Arzon mahsulot" deb chiqarilsin.

matn = input("Mahsulot va narxni kiriting: ")

narx = matn.split("-")

son = narx[1].split()[0]

son = int(son)

if son > 5000000:
    print("Qimmat mahsulot")
else:
    print("Arzon mahsulot")