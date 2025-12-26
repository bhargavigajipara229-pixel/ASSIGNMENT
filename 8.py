
def is_sublist(main_list, sub_list):
    n = len(sub_list)
    for i in range(len(main_list) - n + 1):
        if main_list[i:i+n] == sub_list:
            return True
    return False

main_list = [1, 2, 3, 4, 5, 6]
sub_list = [3, 4, 5]

if is_sublist(main_list, sub_list):
    print("The list contains the sublist.")
else:
    print("The list does not contain the sublist.")
