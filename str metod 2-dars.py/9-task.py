# 9-MASALA: Kiritilgan qiymatni tekshirish

# Foydalanuvchidan bitta qiymat matn sifatida qabul qilinsin. Agar kiritilgan qiymat faqat raqamlardan iborat bo'lsa, songa aylantirilib, juft yoki toqligi aniqlansin. Agar raqam bo'lmasa - "Bu son emas" deb chiqarilsin.

qiymat = input("Qiymat kiriting: ")

if qiymat.isdigit():
    son = int(qiymat)

    if son % 2 == 0:
        print("Son juft")
    else:
        print("Son toq")
else:
    print("Bu son emas")