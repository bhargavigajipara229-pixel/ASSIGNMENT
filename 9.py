
numbers = list(map(int, input("Enter numbers separated by space: ").split()))


unique_numbers = sorted(set(numbers))

if len(unique_numbers) < 2:
    print("Second smallest number does not exist.")
else:
    print("Second smallest number is:", unique_numbers[1])
