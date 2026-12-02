# ## ) Binary to Decimal

# **Vazifa:**

# Ikkilik sanoq tizimidagi satr ko‘rinishidagi son (masalan, `1011`) beriladi. Uni **o‘nlik**ka o‘tkazing.

# **Kirish:** bitta satr `b` (`0` va `1`lardan tashkil topgan)

# **Chiqish:** bitta butun son

# **Qoidalar/Izohlar:**

# - Oldingi `0`lar ruxsat etiladi (`0011` → `3`).

# **Testlar:**

b = input("Ikkilik son kiriting: ")

son = int(b, 2)

print(son)