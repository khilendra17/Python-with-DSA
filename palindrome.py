# day 2 code

# Palindrome Number or String

def is_palindrome(s):
    s = s.lower().replace(" ", "")
    return s == s[::-1]

choice = input("Check for number (n) or string (s)? ").lower()
if choice == 'n':
    num = input("Enter a number: ")
    if is_palindrome(num):
        print(f"{num} is a palindrome number")
    else:
        print(f"{num} is not a palindrome number")
elif choice == 's':
    string = input("Enter a string: ")
    if is_palindrome(string):
        print(f"'{string}' is a palindrome string")
    else:
        print(f"'{string}' is not a palindrome string")
else:
    print("Invalid choice")