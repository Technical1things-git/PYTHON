a = [1212, 111, 456, 897, 111]

for i in range(0, len(a)):
    for j in range(i + 1, len(a)):
        if a[i] == a[j]:
            print(a[j])
