# 6-MASALA: Login yaratish

# Foydalanuvchidan ism va familiya alohida qabul qilinsin. Ikkalasi kichik harflarga o'tkazilib, bo'sh joylarsiz birlashtirilib, login sifatida ekranga chiqarilsin.


ism = input("Ismingizni kiriting: ")
familiya = input("Familiyangizni kiriting: ")

ism = ism.lower().strip()
familiya = familiya.lower().strip()

login = ism + familiya

print("Login:", login)