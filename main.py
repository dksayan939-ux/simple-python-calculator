num1 = input("Enter first number: ")
operation = input("Enter operation (+,-,*,/): ")
num2 = input("Enter second number ")
if operation == "+":
    print(int(num1) + int(num2)) 
elif operation == "-":
     print(int(num1) - int(num2))
elif operation == "*":
    print(int(num1) * int(num2))
elif operation == "/":
    if int(num2) != 0:
      print(int(num1) / int(num2))
    else:
        print("Error: Division by zero!")
        



