# ## String metodlariga bo’gliq masalalar

# 1-MASALA: Email tekshirish

# Foydalanuvchidan email manzili qabul qilinsin. Email pastki registrga(lower case) o'tkazilib, bo'sh joylardan tozalansin. Agar email tarkibida "@" belgisi bo'lsa va ".com" yoki ".uz" bilan tugasa - "Email to'g'ri" deb chiqarilsin, aks holda "Email noto'g'ri" deb chiqarilsin.

# | Input | Output |
# | --- | --- |
# | email=" Aziz@Mail.Com " | Email to'g'ri |
# | email="aziz.mail.uz" | Email noto'g'ri |
# | email="  Dilnoza@Gmail.Uz  " | Email to'g'ri |
# | email="sardor@mail.ru" | Email noto'g'ri |

# 2-MASALA: Parol kuchini aniqlash

# Foydalanuvchidan parol qabul qilinsin. Agar parol uzunligi 8 tadan kam bo'lmasa va tarkibida kamida bitta raqam bo'lsa - "Parol kuchli" deb, aks holda "Parol kuchsiz" deb chiqarilsin.

# | Input | Output |
# | --- | --- |
# | parol="salom2025" | Parol kuchli |
# | parol="salomdunyo" | Parol kuchsiz |
# | parol="a1b2c3d4" | Parol kuchli |
# | parol="qisqa1" | Parol kuchsiz |

# 3-MASALA: Ism-familiyani formatlash

# Foydalanuvchidan ism-familiya qabul qilinsin (masalan: " aziz KARIMOV "). Ortiqcha bo'sh joylar olib tashlansin va har bir so'zning birinchi harfi katta qilib chiqarilsin.

# | Input | Output |
# | --- | --- |
# | ism_familiya=" aziz KARIMOV " | Aziz Karimov |
# | ism_familiya="  malika   yusupova  " | Malika Yusupova |
# | ism_familiya="SARDOR TOSHEV" | Sardor Toshev |
# | ism_familiya="  javlon   nortoyev " | Javlon Nortoyev |

# 4-MASALA: Telefon raqamni tozalash

# Foydalanuvchidan telefon raqami turli belgilar bilan qabul qilinsin (masalan: "+998 90 123-45-67"). Faqat raqamlarni ajratib olib, yangi qator sifatida ekranga chiqarilsin.

# | Input | Output |
# | --- | --- |
# | telefon="+998 90 123-45-67" | 998901234567 |
# | telefon="(90) 555 66 77" | 905556677 |
# | telefon="99-887-66-55" | 998876655 |
# | telefon="+998(93) 111-22-33" | 998931112233 |

# 5-MASALA: Mahsulot narxini ajratib olish

# "Noutbuk - 8500000 som" ko'rinishidagi matn berilgan. Matndan faqat narx qismi ajratib olinsin, songa aylantirilsin va agar narx 5000000 so'mdan katta bo'lsa - "Qimmat mahsulot", aks holda "Arzon mahsulot" deb chiqarilsin.

# | Input | Output |
# | --- | --- |
# | matn="Noutbuk - 8500000 som" | Qimmat mahsulot |
# | matn="Sichqoncha - 45000 som" | Arzon mahsulot |
# | matn="Telefon - 6000000 som" | Qimmat mahsulot |
# | matn="Quloqchin - 120000 som" | Arzon mahsulot |

# 6-MASALA: Login yaratish

# Foydalanuvchidan ism va familiya alohida qabul qilinsin. Ikkalasi kichik harflarga o'tkazilib, bo'sh joylarsiz birlashtirilib, login sifatida ekranga chiqarilsin.

# | Input | Output |
# | --- | --- |
# | ism="Aziz", familiya="Karimov" | azizkarimov |
# | ism="Dilnoza", familiya="Yusupova" | dilnozayusupova |
# | ism="SARDOR", familiya="TOSHEV" | sardortoshev |
# | ism="Malika", familiya="Rahimova" | malikarahimova |

# 7-MASALA: Xabarni filtrlash

# Foydalanuvchidan bitta xabar matni qabul qilinsin. Oldindan berilgan taqiqlangan so'zlar ro'yxati asosida (masalan: "ahmoq", "yomon", "spam") xabar tekshirilsin. Agar shu so'zlardan biri xabarda uchrasa - "Xabarda taqiqlangan so'z bor" deb, aks holda "Xabar yuborildi" deb chiqarilsin.

# | Input | Output |
# | --- | --- |
# | xabar="Salom, qandaysiz?" | Xabar yuborildi |
# | xabar="Sen juda ahmoq ekansan" | Xabarda taqiqlangan so'z bor |
# | xabar="Bu reklama spam xabar" | Xabarda taqiqlangan so'z bor |
# | xabar="Bugun ob-havo yaxshi" | Xabar yuborildi |

# 8-MASALA: Chek summasini hisoblash

# "Non-5000,Sut-12000,Yog'-25000" ko'rinishidagi chek matni berilgan. Matn mahsulot va narxlarga ajratilib, barcha narxlar yig'indisi hisoblanib, umumiy summa ekranga chiqarilsin.

# | Input | Output |
# | --- | --- |
# | chek="Non-5000,Sut-12000,Yog'-25000" | Umumiy summa: 42000 som |
# | chek="Choy-8000,Shakar-15000" | Umumiy summa: 23000 som |
# | chek="Guruch-18000,Makaron-9000,Tuz-2000" | Umumiy summa: 29000 som |
# | chek="Yumurta-30000" | Umumiy summa: 30000 som |

# 9-MASALA: Kiritilgan qiymatni tekshirish

# Foydalanuvchidan bitta qiymat matn sifatida qabul qilinsin. Agar kiritilgan qiymat faqat raqamlardan iborat bo'lsa, songa aylantirilib, juft yoki toqligi aniqlansin. Agar raqam bo'lmasa - "Bu son emas" deb chiqarilsin.

# | Input | Output |
# | --- | --- |
# | qiymat="24" | Son juft |
# | qiymat="salom" | Bu son emas |
# | qiymat="17" | Son toq |
# | qiymat="12a" | Bu son emas |

# 10-MASALA: Talabani ro'yxatdan qidirish

# "Aziz, Dilnoza, Sardor, Malika, Javlon" ko'rinishidagi talabalar ro'yxati berilgan. Foydalanuvchidan bitta ism qabul qilinsin va shu ism ro'yxatda mavjudligi (katta-kichik harflarga qaramasdan) tekshirilib, natija ekranga chiqarilsin.

# | Input | Output |
# | --- | --- |
# | ism="malika" | Talaba ro'yxatda mavjud |
# | ism="Kamol" | Talaba ro'yxatda mavjud emas |
# | ism="AZIZ" | Talaba ro'yxatda mavjud |
# | ism="Zilola" | Talaba ro'yxatda mavjud emas |

email = input("Email kiriting: ")

email = email.lower().strip()

if "@" in email and (email.endswith(".com") or email.endswith(".uz")):
    print("Email to'g'ri")
else:
    print("Email noto'g'ri")