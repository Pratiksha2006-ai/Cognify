passw=input("Enter Password: ")

if len(passw)<6:
    print("Weak Password")
elif (any(c.islower()for c in passw)and
     any(c.isupper()for c in passw)and
     any(c.isdigit()for c in passw)and
     any(c in "!@#$%^&*() for c in passw")):
     print("Strong Password")
else:
    print("Medium Password")
