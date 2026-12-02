# ## 3 xonali va toq son tekshiruvi

# **Vazifa:** A soni berilgan. Dastur bu son **toq** va **3 xonali** ekanligini aniqlaydi.

# **Kirish:** bitta butun son `A`

# **Chiqish:** `True` yoki `False`

numb = int(input("son kiriting "))

cnt = 0
i = 0
copy = numb
 while numb > 0:
    cnt += 1
    numb = numb // 10

    if copy % 2 == 1:
        print(f"toq vq {cnt} xonali")
    else:
        print(f"juft va {cnt} xonali")
