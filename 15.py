
n = 7

a, b = 0, 1

fibonacci = []

for i in range(n + 1):
    fibonacci.append(a)
    a, b = b, a + b

print("First few Fibonacci numbers are:", fibonacci)
