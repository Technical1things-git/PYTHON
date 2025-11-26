for i in range(5, 0, -1):
    if i % 2 != 0:
        for j in range(0, i):
            print(" ", end="")
        for k in range(0, 5 - i + 1):
            if k == 0 or k == 5 - i:
                print("1", end=" ")
            else:
                print("2", end=" ")

        print(end="\n")
