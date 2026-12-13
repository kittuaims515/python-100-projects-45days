print("P38_Factorial_Calculator.py")
try:
 term = int(input("Enter a number to calculate its factorial: "))
 if term < 0:
    print("Enter the number greater than or equals to 0: ")
 else:
   result = 1
   for dig in range(1, term+1):
    temp = result
    result = dig * result
    print(temp,"*",dig, "=", result)
   print("The factorial of", term, "is: ", result)
except ValueError:
 print("Invalid input! Enter the Numeric Values")

