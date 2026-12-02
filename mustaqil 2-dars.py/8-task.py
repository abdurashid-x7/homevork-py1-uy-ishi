# ## Raqamlari teskari bo‘lgan tub sonlar (2 xonali ichida)

# **Vazifa:**

# 100 dan kichik sonlar ichidan raqamlari **bir-biriga teskari** va **ikkalasi ham tub** bo‘lgan juftliklarni toping.

# **Kirish:** oraliq `10–99`

# **Chiqish:** teskari juftliklar ro‘yxati

# **Testlar:**


for i in range(10, 100):
    a = str(i)[::-1]
    a = int(a)

    cnt1 = 0
    cnt2 = 0

    for j in range(1, i + 1):
        if i % j == 0:
            cnt1 += 1

    for j in range(1, a + 1):
        if a % j == 0:
            cnt2 += 1

    if cnt1 == 2 and cnt2 == 2 and a < 100 and i < a:
        print(i, a)