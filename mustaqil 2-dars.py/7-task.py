# // ## Bo‘luvchilar soni aniq 9 ga teng bo‘lgan sonlar

# // **Vazifa:**

# // 1000 dan kichik barcha sonlar ichidan **bo‘luvchilari soni aynan 9** bo‘lgan sonlarni toping.

# // **Kirish:** oraliq `1–999`

# // **Chiqish:** sonlar ro‘yxati

# // **Testlar:**

for i in range(1, 1000):
    cnt = 0

    for j in range(1, i + 1):
        if i % j == 0:
            cnt += 1

    if cnt == 9:
        print(i, end=" ")