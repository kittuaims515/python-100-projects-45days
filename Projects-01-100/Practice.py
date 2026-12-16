numbers = []
while True:
    digits = input("Enter the numbers: ")
    try:
     if digits.lower().strip() == "stop":
        break
     numbers.append(int(digits))
    except ValueError:
       print("enter the numbers only, only stop is valid")
if len(numbers)==0:
  print("No numbers available.")
else:
    print("We can calculate the median.")
    numbers.sort()
    print(numbers)
    print(len(numbers))
    middle = len(numbers)//2
    if len(numbers)%2==0: 
     print(middle)
     print(numbers[middle])
     middles = middle-1
     print(middles)
     print(numbers[middles])
     median = float((numbers[middle]+numbers[middles])/2)
     print(round(median,2))
    else:  
     print(middle)
     print(numbers[middle])
