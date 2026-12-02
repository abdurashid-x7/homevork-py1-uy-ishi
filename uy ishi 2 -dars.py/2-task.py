# ## Count Vowels in String

# **Vazifa:**

# Satr beriladi. Undagi **unli harflar sonini** toping.

# **Kirish:** bitta satr `s`

# **Chiqish:** bitta butun son (unlilar soni)

# **Qoidalar/Izohlar:**

# - Unlilar to‘plami (standart): `a, e, i, o, u` (katta-kichik farqsiz).
# - Kerak bo‘lsa, tilga mos qo‘shimcha unlilarni kiritish mumkin.

# **Testlar:**

s = input("Matn kiriting: ")

unlilar = "aeiou"
soni = 0

s = s.lower()

for i in s:
    if i in unlilar:
        soni += 1

print(soni)