def palin():
    s=input("Enter String: ")
    if s==s[::-1]:
        print("String is Palindrome")
    else:
        print("String is not Palindrome")
palin()
