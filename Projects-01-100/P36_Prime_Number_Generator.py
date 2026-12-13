print("P36_Prime_Number_Generator.py")
try:
 num = int(input("Please Enter the end number: "))
 print("Prime numbers up to", num,":")
 if num <=1:
    print("enter the number greater than 1")
 else:
  for number in range(2, num+1):
     is_prime = True
     for divisor in range(2, number):
         if number % divisor == 0:
             is_prime = False
             break
     if is_prime:
         print(number, end=" ")
except ValueError:
  print("Invalid input! Enter the Numeric Values")