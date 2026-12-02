# ## ) Number of Steps to Zero

# **Vazifa:**

# `n` beriladi. Quyidagicha amal qilamiz va `0`ga yetguncha **necha qadam** ketishini sanaymiz:

# - Agar `n` **juft** bo‘lsa → `n = n/2`
# - Agar `n` **toq** bo‘lsa → `n = n - 1`

# **Kirish:** bitta butun son `n` (`n ≥ 0`)

# **Chiqish:** bitta butun son (qadamlar soni)

# **Qoidalar/Izohlar:**

# - `0` uchun qadamlar soni `0`.
# - Bu masala “Reduce Number to Zero” nomi bilan mashhur.

# **Testlar:**

n = int(input("Son kiriting: "))

qadam = 0

while n > 0:
    if n % 2 == 0:
        n = n // 2
    else:
        n = n - 1

    qadam += 1

print(qadam)