
my_dict = {'apple': 50, 'banana': 20, 'orange': 40, 'grape': 10}

ascending_dict = dict(sorted(my_dict.items(), key=lambda item: item[1]))

descending_dict = dict(sorted(my_dict.items(), key=lambda item: item[1], reverse=True))

print("Original Dictionary:", my_dict)
print("Ascending Order by Value:", ascending_dict)
print("Descending Order by Value:", descending_dict)
