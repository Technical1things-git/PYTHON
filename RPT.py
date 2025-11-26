a = [111, 505, 57, 111, 77, 505]

counts = {}

for num in a:
    if num in counts:
        counts[num] += 1
    else:
        counts[num] = 1

b = {"repeating": [], "non-repeating": []}
for num, counts in counts.items():
    if counts > 1:
        b['repeating'].append(num)
    else:
        b['non-repeating'].append(num)

print("a=", a)
print(b)
