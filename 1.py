student = {} 
sub = ['maths', 'science', 'english', 'computer']

while True:
    print("1. enter your data")
    print("2. exit")
    choice = input("enter your choice:")

    if choice == "1":
        sub = {
            "maths": (input("enter marks for maths:")),
            "science": (input("enter marks for science:")),
            "english": (input("enter marks for english:")),
            "computer": (input("enter marks for computer:"))
        }

        print(sub.values())
        for i in sub.values():
            if i <= 100:
                continue
            else:
                break

        total = sum(sub.values())
        average = total/4

        sub["total"] = total
        average["average"] = average

        student[] = sub

    elif choice == "2":
        break
    else:
        print("Invalid choice. Please try again.")

    print("\n--- Student Report ---")
for name, data in student.items():
    print(f"\n{name}:")
    for key, value in data.items():
        print(f"{key}: {value}") 

