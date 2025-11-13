# 1-masala
ism = input("Ismingizni kiriting: ")
print(ism.upper())


# 2-masala
matn = "PyThOn DaStUrLaSh"
print(matn.lower())


# 3-masala
parol = input("Parolni kiriting: ")
if parol.lower() == "admin":
    print("Xavfsiz parol emas")
else:
    print("Parol qabul qilindi")


# 4-masala
matn = input("Matn kiriting: ")
print(matn.strip())


# 5-masala
email = input("Email manzilingizni kiriting: ")
print("Tozalangan email:", email.strip())


# 6-masala
matn = input("Matn kiriting: ")
print(matn.lstrip())


# 7-masala
matn = input("Matn kiriting: ")
print(matn.rstrip())


# 8-masala
matn = "Men python o'rganyapman"
print(matn.replace("python", "Java"))


# 9-masala
tel = input("Telefon raqamingizni kiriting (masalan: +998-90-123-45-67): ")
print(tel.replace("-", " "))
