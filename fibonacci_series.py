# day 2 code

# Fibonacci Series

n_terms = int(input("How many terms? "))
a, b = 0, 1
count = 0
if n_terms <= 0:
    print("Please enter a positive integer")
elif n_terms == 1:
    print("Fibonacci sequence up to", n_terms, ":")
    print(a)
else:
    print("Fibonacci sequence:")
    while count < n_terms:
        print(a, end=' ')
        nth = a + b
        a = b
        b = nth
        count += 1