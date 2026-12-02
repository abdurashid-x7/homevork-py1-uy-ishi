# ## 1) Palindrome Number

# **Vazifa:**

# Butun son beriladi. Agar sonni teskari yozganda ham o‘zi bilan teng bo‘lsa → `True`, aks holda `False`.

# **Kirish:** bitta butun son `n`

# **Chiqish:** `True` yoki `False`

# **Qoidalar/Izohlar:**

# - Manfiy sonlar odatda **palindrom emas** (chunki `121` teskari yozilganda `121-` bo‘ladi).
# - `0` palindrom hisoblanadi.
# - Oldinda `0`lar bo‘lishi son ko‘rinishida odatda bo‘lmaydi (masalan, `010` bu raqam sifatida `10`).

n = int(input("Son kiriting: "))

if n < 0:
    print("False")
else:
    teskari = str(n)[::-1]

    if str(n) == teskari:
        print("True")
    else:
        print("False")