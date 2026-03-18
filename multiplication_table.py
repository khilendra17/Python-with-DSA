# day 2 code

# Multiplication Tables

print("Multiplication Table for 1 to 10:")
for i in range(1, 11):
    for j in range(1, 11):
        print(f"{i} x {j} = {i*j}", end="\t")
    print()

print("\nMultiplication Table for 11 to 20:")
for i in range(11, 21):
    for j in range(1, 11):
        print(f"{i} x {j} = {i*j}", end="\t")
    print()