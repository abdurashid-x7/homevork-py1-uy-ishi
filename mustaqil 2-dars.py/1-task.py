# ## 1) Ikkala sonning toqligini aniqlash

# **Vazifa:** A va B sonlari berilgan. Dastur ikkala son ham **toq** ekanligini aniqlaydi.

# **Kirish:** ikki butun son `A B`

# **Chiqish:** `True` agar ikkisi ham toq bo‘lsa, aks holda `False`

numb1 = int(input("A sonni kiriting "))
num2 = int(input("B sonni kiriting "))

if numb1 % 2 == 1 and num2 % 2 == 1:
    print("True ")
else:
    print("False ")    