print("P35_Prime_Number_Checker.py")
try:
  num = int(input("Enter the number: "))
  if num <= 1: 
      print("Numbers must be greater than 1 to be prime.")
  else: 
     is_prime = True
     for dig in range(2, num):
      result = num % dig
      print(num, "%", dig, "=", result)
      if(num%dig)==0:
         is_prime = False
         break
     if is_prime:
       print(num, "is prime number")
     else:
       print(num, "is not a prime number")    
            
   
except ValueError:
  print("Invalid input! Enter the Numeric Values")