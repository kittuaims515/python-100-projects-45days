print("P39_Sum_of_Numbers.py")
nums=[]
selected_nums = []

while True:
    digits = input("Enter the numbers: ")
    try:
     if digits.lower().strip() == "stop":
        break
     nums.append(int(digits))
    except ValueError:
       print("enter the numbers only, only stop is valid")
print(nums)
"""while True:
 try:
  minimum = int(input("Enter the minimum number: "))
  break
 except ValueError:
        print("Invalid input! Please enter a number.")"""
print("length of the num:", len(nums))
minimum = len(nums)
for numbers in nums:
   if numbers > minimum:
    selected_nums.append(numbers)

print(selected_nums)
total = 0

for num in selected_nums:
   total = total + num
   print("Running total:", total)

print("Final total:", total)
