import time
print("P40_Statistics_Calculator.py")

numbers = []  # Create an empty list to store the numbers

while True:  # Keep accepting numbers until the user enters stop
    try:
        nums = input("Enter the numbers: ")  # Get input from the user

        if nums.lower().strip() == "stop":  # Check whether the user wants to stop
            break  # Exit the while loop

        else:
            numbers.append(int(nums))  # Convert the input to an integer and add it to the list

    except ValueError:  # Handle input that cannot be converted into an integer
        print("Enter the numbers only, only stop is valid")




length = len(numbers)
print("Length of the numbers is:", length)
time.sleep(2)
if length==0:
  print("No numbers available.")
else:
  print(numbers,"\n")  # Display the completed list
  numbers.sort()
  time.sleep(2)
  print(numbers,"\n")
  print("This is the sum of the numbers")
  total = 0
  for dig in numbers:
     total = total + dig
  print("Total sum:", total)
  time.sleep(2)
  print("This is the Average of the numbers")
  average = total / length
  print("Average:", average)
  small=numbers[0]
  for digs in numbers:
   if small > digs:
     small = digs  
     time.sleep(2)
  print("smallest number:",small)
  large=numbers[0]
  for digss in numbers:
   if large < digss:
     large = digss
     time.sleep(2)
  print("largest number:",large)
  num_range= large-small
  print("Range is", num_range)
  middle = len(numbers) // 2
  if len(numbers) % 2 == 0:
    median = (numbers[middle] + numbers[middle - 1]) / 2
  else:
    median = numbers[middle]
  print("Median:", median)


     

     
  