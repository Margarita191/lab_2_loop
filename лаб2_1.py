n = int(input("Введіть N = "))
s = 0
for i in range(1, n + 1):
    if i % 5 == 0 or i % 3 == 0:
        s += i
print("Сума =", s)
input()
