def temp():
    t=float(input("Enter Temperature: "))
    unit=input("Enter Unit(C or F): ")
    if unit=='C' or unit=='c':
        f=(t*9/5)+32
        print("Temperature in Fahrenheit:",f)
    elif unit=='F' or unit=='f':
        c=(t-32)*5/9
        print("Temperature in Celcius:",c)
    else:
        print("Invalid Unit")
temp()
        
    
