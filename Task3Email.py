def email():
    e=input("Enter Email: ")
    if '@' in e and '.' in e:
        print("Email is Valid:",e)
    else:
        print("Email is not valid")
email()
