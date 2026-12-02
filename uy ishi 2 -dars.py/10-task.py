# Gapni so'zlarga ajratish va birlashtirish

# Foydalanuvchidan bitta gap qabul qilinsin. Gap so'zlarga ajratilib, so'zlar teskari tartibda "-" belgisi bilan birlashtirilib chiqarilsin.

gap = input("Gap kiriting: ")

sozlar = gap.split()

sozlar.reverse()

natija = "-".join(sozlar)

print(natija)