print("break example")
for i in range(1, 11):
    if i == 5:
        break        # loop ikkade aagipotundi
    print(i)

print("continue example")
for i in range(1, 11):
    if i == 5:
        continue     # 5 ni matrame skip chestundi
    print(i)