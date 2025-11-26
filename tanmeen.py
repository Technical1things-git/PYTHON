a = [111, 505, 57, 111, 77, 505]

repeating = []
non_repeating = []

for num in a:
    if a.count(num) > 1:
        if num not in repeating:
            repeating.append(num)
    else:
        non_repeating.append(num)

b = {
    "repeating": repeating,
    "non-repeating": non_repeating
}

print(b)
