str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

# Remove spaces and convert to lowercase
str1 = str1.replace(" ", "").lower()
str2 = str2.replace(" ", "").lower()

if len(str1) != len(str2):
    print("Not Anagrams")
else:
    count = [0] * 256

    for ch in str1:
        count[ord(ch)] += 1

    for ch in str2:
        count[ord(ch)] -= 1

    is_anagram = True

    for value in count:
        if value != 0:
            is_anagram = False
            break

    if is_anagram:
        print("Strings are Anagrams")
    else:
        print("Strings are Not Anagrams")
