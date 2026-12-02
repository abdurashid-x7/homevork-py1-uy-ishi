# ## Armstrong Number (Narcissistic Number)

# **Vazifa:**

# Butun son `n` beriladi. Agar uning **har bir raqami** son raqamlari soniga teng darajaga ko‘tarilib, **yig‘indisi** `n`ga teng bo‘lsa → `True`, aks holda `False`.

# **Kirish:** bitta butun son `n`

# **Chiqish:** `True` yoki `False`

# **Qoidalar/Izohlar:**

# - `k` xonali son uchun tekshiruv: `sum(raqam^k) == n`.
# - 1 xonali barcha sonlar (0–9) Armstrong.

# **Testlar:**

n = int(input("Son kiriting: "))

son = n
raqamlar = len(str(n))
yigindi = 0

while son > 0:
    raqam = son % 10
    yigindi += raqam ** raqamlar
    son = son // 10

if yigindi == n:
    print("True")
else:
    print("False")