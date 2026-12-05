print("P34_Multiplication_Table_Generator.py")
try:
 num = int(input("Enter the number"))
 for dig in range(1, 11):
    print(num, "*",dig, "=", dig*num)
except ValueError:
  print("Invalid input! Please enter a number.")
   