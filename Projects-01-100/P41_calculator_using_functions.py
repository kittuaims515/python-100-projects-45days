print("P41_calculator_using_functions.py")
Var_A = int(input("Enter the First Value: "))
Var_B = int(input("Enter the Second Value: "))

def add(a: int, b: int) -> int:
     result = a + b
     return result
def sub(a: int, b: int)-> int:
     result = a - b
     return result
def mul(a: int, b: int)-> int:
        result = a * b
        return result
def div(a: int, b: int) -> float| None:
        if b == 0:
            print("Error: Cannot divide by zero.")  
            return None
        else:
            result = a/b
            return result
while True:  
    AcTion = input("Choose an action (+, -, *, /): ")     
    if AcTion == "+":
            print(add(Var_A, Var_B))
            break
    elif AcTion == "-":
            print(sub(Var_A, Var_B))
            break
    elif AcTion == "*":  
            print(mul(Var_A, Var_B))
            break
    elif AcTion == "/":
        result = div(Var_A, Var_B)
        if result is not None:
           print(result)
           break
    else:
        print("Invalid input! Please try again.")



   