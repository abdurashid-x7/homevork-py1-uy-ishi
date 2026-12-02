# ## 6) 1 + 11 + 111 + ... + (n ta 1) yig‘indisi

# **Vazifa:**

# Berilgan `n` bo‘yicha `1`, `11`, `111`, ... kabi ketma-ketlikdan yig‘indini toping.

# **Kirish:** bitta butun son `n`

# **Chiqish:** yig‘indi qiymati

# **Testlar:**

numb = int(input("son kirting "))

yigindi = 0

for i in range(1,numb+1):
    cnt  = 0
    for j in range(1,i+1):
        cnt = cnt * 10 + 1
    print(cnt)
    yigindi += cnt

print(f"\n{yigindi}")