string1 = input("Enter the string: ")
string2 = input("Enter the second string: ")

stringn = string2[0] + string1[1:] + string1[0] + string2[1:]

print(stringn)
