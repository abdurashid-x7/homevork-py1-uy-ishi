# ## 9) Do‘stona sonlar (Amicable Numbers)

# **Vazifa:**

# Agar ikki sonning **bo‘luvchilari yig‘indisi** bir-biriga teng bo‘lsa, ular **do‘stona sonlar** deyiladi. 50 000 dan kichik barcha do‘stona son juftlarini toping.

# **Kirish:** sonlar oraliq (1–50 000)

# **Chiqish:** do‘stona juftliklar ro‘yxati

# **Testlar:**

for i in range(1, 50000):
    cnt1 = 0

    for j in range(1, i):
        if i % j == 0:
            cnt1 += j

    a = cnt1
    cnt2 = 0

    for j in range(1, a):
        if a % j == 0:
            cnt2 += j

    if cnt2 == i and a > i and a < 50000:
        print(i, a)