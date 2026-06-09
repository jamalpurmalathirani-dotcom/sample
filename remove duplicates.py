string = input("Enter a string: ")

result = ""

for ch in string:
    found = False

    for r in result:
        if ch == r:
            found = True
            break

    if not found:
        result += ch

print("String after removing duplicates:", result)
