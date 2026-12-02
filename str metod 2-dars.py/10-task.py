# 10-MASALA: Talabani ro'yxatdan qidirish

# "Aziz, Dilnoza, Sardor, Malika, Javlon" ko'rinishidagi talabalar ro'yxati berilgan. Foydalanuvchidan bitta ism qabul qilinsin va shu ism ro'yxatda mavjudligi (katta-kichik harflarga qaramasdan) tekshirilib, natija ekranga chiqarilsin.

talabalar = "Aziz, Dilnoza, Sardor, Malika, Javlon"

ism = input("Ism kiriting: ")

talabalar = talabalar.lower().split(", ")
ism = ism.lower().strip()

if ism in talabalar:
    print("Talaba ro'yxatda mavjud")
else:
    print("Talaba ro'yxatda mavjud emas")