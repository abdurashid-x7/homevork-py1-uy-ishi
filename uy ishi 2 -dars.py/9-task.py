# 9) So'zni almashtirish

# Foydalanuvchidan bitta gap qabul qilinsin. Gap tarkibidagi "yomon" so'zi "yaxshi" so'ziga almashtirilsin va yangi gap bilan birga, gapda nechta "yaxshi" so'zi borligi ham chiqarilsin.

gap = input("Gap kiriting: ")

yangi_gap = gap.replace("yomon", "yaxshi")

soni = yangi_gap.count("yaxshi")

print("Yangi gap:", yangi_gap)
print("Yaxshi so'zi soni:", soni)