# ## 5) Perfect Number

# **Vazifa:**

# Agar **o‘zidan tashqari** barcha **musbat bo‘luvchilar** yig‘indisi sonning o‘ziga teng bo‘lsa → `Perfect`, aks holda `Not Perfect`.

# **Kirish:** bitta butun son `n`

# **Chiqish:** `Perfect` yoki `Not Perfect`

# **Qoidalar/Izohlar:**

# - Klassik perfect sonlar: `6, 28, 496, 8128, …`
# - `1` — `Not Perfect` (bo‘luvchisi faqat `1`, yig‘indi `0` deb olinadi yoki `0`/`1` talqin qilinmaydi — ammo standartda perfect emas).

# **Testlar:**

n = int(input("Son kiriting: "))

yigindi = 0

for i in range(1, n):
    if n % i == 0:
        yigindi += i

if yigindi == n and n > 1:
    print("Perfect")
else:
    print("Not Perfect")