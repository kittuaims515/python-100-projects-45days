try:
 age = int(input("Enter your age:"))
 print("your age is: ", age)
except ValueError:
  print("Invalid input! Enter the Numeric Values")