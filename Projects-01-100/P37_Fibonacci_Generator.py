print("P37_Fibonacci_Generator.py")
a = 0
b = 1
try:
 term = int(input("How many Fibonacci terms do you want? "))
 if term <= 0:
  print("Enter the number greater than 0: ")
 elif term == 1:
   print(a)
 elif term == 2:
   print (a, end=" ")
   print (b, end=" ")
 else:
    print (a, end=" ")
    print (b, end=" ")
    for dig in range(0, term-2):
     temp = a+b
     a=b
     b=temp
     print (b, end=" ")
except ValueError:
  print("Invalid input! Enter the Numeric Values")