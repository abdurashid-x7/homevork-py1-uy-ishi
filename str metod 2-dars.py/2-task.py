# 2-MASALA: Parol kuchini aniqlash

# Foydalanuvchidan parol qabul qilinsin. Agar parol uzunligi 8 tadan kam bo'lmasa va tarkibida kamida bitta raqam bo'lsa - "Parol kuchli" deb, aks holda "Parol kuchsiz" deb chiqarilsin.


parol = input("Parol kiriting: ")

raqam = False

for i in parol:
    if i.isdigit():
        raqam = True

if len(parol) >= 8 and raqam:
    print("Parol kuchli")
else:
    print("Parol kuchsiz")