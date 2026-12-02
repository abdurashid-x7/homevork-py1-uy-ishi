# ## Son ichidagi toq raqamlarni chiqarish

# **Vazifa:** Foydalanuvchidan son olinadi. Uning raqamlari ichidan faqat **toq** raqamlarni chiqaring (tartib saqlanadi).

# **Kirish:** bitta butun son `N`

# **Chiqish:** toq raqamlar ketma-ketligi

# **Testlar:**

numb = int(input("son kirit "))
i = 0
while  numb > 0:
    if numb % 2 == 1:
        i = numb % 10
        print(i, end=" ")
    numb //= 10
    