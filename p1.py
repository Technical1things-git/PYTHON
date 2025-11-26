a = 1
for i in range(4, 0, -1):
    for j in range(0, i):
        print(" ", end="")
    for k in range(0, 4 - i + 1):
        print(a, end=" ")
        a += 1
    print(end="\n")
