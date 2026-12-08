answer = input("Enter yes or no: ").lower().strip()

while answer != "yes" and answer != "no":
  print("invalid input!")
  answer = input("Enter yes or no: ").lower().strip()

print("Your response is:", answer)
