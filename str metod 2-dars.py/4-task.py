# 4-MASALA: Telefon raqamni tozalash

# Foydalanuvchidan telefon raqami turli belgilar bilan qabul qilinsin (masalan: "+998 90 123-45-67"). Faqat raqamlarni ajratib olib, yangi qator sifatida ekranga chiqarilsin.

telefon = input("Telefon raqam kiriting: ")

natija = ""

for i in telefon:
    if i.isdigit():
        natija += i

print(natija)