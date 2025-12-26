
def factorial(num):
    fact = 1
    for i in range(1, num + 1):
        fact *= i
    return fact

def odd_series(n):
    total = 0
    odd = 1
    for i in range(n):
        total += (odd ** 2) / factorial(odd)
        odd += 2
    return total

def even_series(n):
    total = 0
    even = 2
    for i in range(n):
        total += (even ** 2) / factorial(even)
        even += 2
    return total

n = 3

print("Sum of Odd Series:", odd_series(n))
print("Sum of Even Series:", even_series(n))
