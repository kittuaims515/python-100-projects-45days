print("P33_Number_Pattern_Generator.py")
try:
  rows = int(input("How many rows do you want?"))
  if rows <=0:
    print("Please enter a number greater than 0.")
  else:
   for num in range(1, rows+1):
    for dig in range(1, num+1):
        print(dig, end="")
    print("")
except ValueError:
  print("Invalid input! Enter the Numeric Values")
 