def op():
    n1=int(input("Enter Number 1: "))
    n2=int(input("Enter Number 2: "))
    ch=input("Enter Operator(+,-,*,/): ")
    if ch=='+':
        print("Addition: ",n1+n2)
    elif ch=='-':
        print("Subtraction: ",n1-n2)
    elif ch=='*':
        print("Multiplication: ",n1*n2)
    else:
        print("Division: ",n1/n2)
op()
