# ## Sum of Even Fibonacci Numbers

# **Vazifa:**

# `n` **ta** boshlang‘ich Fibonacci sonlari ichidan **faqat juft**larini yig‘indisini toping.

# > Eslatma: Bu yerda n — nechta hadi (1-had 0, 2-had 1), siz istasangiz variantni “≤N bo‘lganlari yig‘indisi”ga ham moslab beraman.
# > 

# **Kirish:** bitta butun son `n` (hadlar soni)

# **Chiqish:** bitta butun son (yig‘indi)

# **Qoidalar/Izohlar:**

# - Fibonacci ketma-ketligi: `0, 1, 1, 2, 3, 5, 8, 13, 21, 34, …`
# - Juft hadlar: `0, 2, 8, 34, 144,`

n = int(input("Hadlar sonini kiriting: "))

a = 0
b = 1
yigindi = 0

for i in range(n):
    if a % 2 == 0:
        yigindi += a

    c = a + b
    a = b
    b = c

print(yigindi)
