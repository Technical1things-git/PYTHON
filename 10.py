a = [0, 1, 2, 3, 4]
b = 0
# print(b)

try:
    b = a[0]
except IndexError:
    b = a[5]
else:
    print(b)
