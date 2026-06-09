string = input("Enter a string: ")

max_substring = ""

for i in range(len(string)):
    current = ""

    for j in range(i, len(string)):
        duplicate = False

        for ch in current:
            if ch == string[j]:
                duplicate = True
                break

        if duplicate:
            break

        current += string[j]

    if len(current) > len(max_substring):
        max_substring = current

print("Longest Substring:", max_substring)
print("Length:", len(max_substring))
