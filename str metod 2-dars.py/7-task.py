# 7-MASALA: Xabarni filtrlash

# Foydalanuvchidan bitta xabar matni qabul qilinsin. Oldindan berilgan taqiqlangan so'zlar ro'yxati asosida (masalan: "ahmoq", "yomon", "spam") xabar tekshirilsin. Agar shu so'zlardan biri xabarda uchrasa - "Xabarda taqiqlangan so'z bor" deb, aks holda "Xabar yuborildi" deb chiqarilsin.

xabar = input("Xabar kiriting: ")

xabar = xabar.lower()

if "ahmoq" in xabar or "yomon" in xabar or "spam" in xabar:
    print("Xabarda taqiqlangan so'z bor")
else:
    print("Xabar yuborildi")
    