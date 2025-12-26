
my_dict = {
    'a': 10,
    'b': 45,
    'c': 30,
    'd': 60,
    'e': 25
}

highest_three = sorted(my_dict.values(), reverse=True)[:3]

print("Highest 3 values:", highest_three)
