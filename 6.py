
string = input("Enter a string: ")


not_index = string.find("not")
poor_index = string.find("poor")


if not_index != -1 and poor_index != -1 and not_index < poor_index:
    
    result = string[:not_index] + "good" + string[poor_index + 4:]
else:
    result = string

print("Result:", result)
