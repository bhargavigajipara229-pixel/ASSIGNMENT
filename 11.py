
tuples_list = [(1, 'a', True), (2, 'b', False), (3, 'c', True)]

list1, list2, list3 = map(list, zip(*tuples_list))

print("List 1:", list1)
print("List 2:", list2)
print("List 3:", list3)
