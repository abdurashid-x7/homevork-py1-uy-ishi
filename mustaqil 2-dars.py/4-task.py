# ## 100 dan kichik, ichida `3` raqami qatnashgan sonlar

# **Vazifa:** 0 dan 99 gacha bo‘lgan sonlardan **raqamlari tarkibida `3`** raqami qatnashganlarini toping. Shuningdek, ularning umumiy sonini hisoblang.

# **Kirish:** sonlar oraliq (0–99)

# **Chiqish:** topilgan sonlar ro‘yxati va ularning soni

# **Testlar:**

numb = int(input("Son kiriting: "))

cnt = 0
i = 0

while i <= numb:
    if i % 10 == 3 or i // 10 % 10 == 3:
        print(i, end=" ")
        cnt += 1

    i += 1

print(f"\nSoni: {cnt}")