# ## 10) Butun sonni ikkilik (binary) tizimga o‘tkazish

# **Vazifa:**

# Foydalanuvchi kiritgan butun sonni **ikkilik sanoq tizimi**ga o‘tkazing.

# **Kirish:** bitta butun son `N`

# **Chiqish:** ikkilik ko‘rinishdagi `string`

# **Testlar:**

n = int(input("Son kiriting: "))

a = ""

while n > 0:
    qoldiq = n % 2
    a = str(qoldiq) + a
    n = n // 2

print(a)