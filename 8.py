a = {1,2,3}
for i in range(10):
    print(a)


a = {1,2,3}  
b = {3,4,5}

a.intersection(a)
print(a.intersection(b))

b.union(a)
print(a.union(a))

a.difference(a)
print(a.difference(b))



a = {10,20,30,30,10,40}
repeating = []
non_repeating = []

b = {
    "repeating": set(repeating),
    "non_repeating": set(non_repeating)
}
print(a)

