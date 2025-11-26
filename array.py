fruits = ["lichi", "banana", "mango", "kiwi"]
t = "kiwi"


def find_index(fruits_array, target):
    for i, fruits in enumerate(fruits_array):
        print(i, fruits, "index number")
        if fruits == target:
            return [i]


print(find_index(fruits, t))
 # type: ignore