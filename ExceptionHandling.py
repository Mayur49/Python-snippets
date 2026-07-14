try:
    x= int(input("Enter any Number : "))

    ans = 10/x
except ZeroDivisionError:
    print("divide by zero is not allowed")
except ValueError:
    print("words is not allowed")
else:
    print(f"ans = {ans}")
finally:
    print("end of program")
    
    