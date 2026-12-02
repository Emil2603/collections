a=int(input("enter"))
try:
    n =0 
    res = 100 / n
    
except ZeroDivisionError:
    print("You can't divide by zero!")
    
except ValueError:
    print("Enter a valid number!")
    
else:
    print("Result is", res)
    
finally:
    print("Execution complete.")


'''
n = 10
try:
    res = n / 0
except ZeroDivisionError:
    print("Can't be divided by zero!")
'''
