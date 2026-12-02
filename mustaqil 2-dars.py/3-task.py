# ## Belgisi va xonaligi

# **Vazifa:** N soni berilgan. Dastur uning **musbat yoki manfiy** ekanligini va **necha xonali** ekanligini aniqlaydi.

# **Kirish:** bitta butun son `N`

# **Chiqish:** `"<belgi> va <xona> xonalik"`

# **Testlar:**\

n = int(input("N sonini kiriting: "))

if n > 0:
    belgi = "Musbat"
elif n < 0:
    belgi = "Manfiy"
else:
    belgi = "Nol"

xona = len(str(abs(n)))

print(belgi, "va", xona, "xonalik")